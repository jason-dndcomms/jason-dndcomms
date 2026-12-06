#!/usr/bin/env bash
# dndcomms.co.kr 전용 HTTPS 가상호스트 추가 (다른 사이트 설정은 건드리지 않음)
#  - 443: www.dndcomms.co.kr (사이트), dndcomms.co.kr (www 로 이동)
#  - 80 : dndcomms.co.kr -> https://www, 기존 www:80 블록에 https 이동 추가(.well-known 은 제외)
# 사전 조건: 인증서가 /etc/letsencrypt/live/www.dndcomms.co.kr/ 에 있을 것 (certbot 으로 이미 발급됨)
# 사용법:  sudo bash enable-https.sh        (실패 시 자동 원복)
set -euo pipefail

VHOSTS="${VHOSTS:-/etc/httpd/conf/httpd-vhosts.conf}"
DROPIN="${DROPIN:-/etc/httpd/conf.d/dndcomms-ssl.conf}"
LIVE="${LIVE:-/etc/letsencrypt/live/www.dndcomms.co.kr}"
ROOT="${ROOT:-/project/www.dndcomms.co.kr}"
HTTPD_TEST="${HTTPD_TEST:-httpd -t}"
RELOAD="${RELOAD:-systemctl reload httpd}"
MARK="# dndcomms-https-redirect"

[ -f "$LIVE/fullchain.pem" ] || { echo "인증서가 없습니다: $LIVE" >&2; exit 1; }
TS=$(date +%Y%m%d%H%M%S)
cp -a "$VHOSTS" "$VHOSTS.bak.$TS"
[ -f "$DROPIN" ] && cp -a "$DROPIN" "$DROPIN.bak.$TS" || true
restore() {
  echo "오류: 원래 설정으로 되돌립니다." >&2
  cp -a "$VHOSTS.bak.$TS" "$VHOSTS"
  if [ -f "$DROPIN.bak.$TS" ]; then cp -a "$DROPIN.bak.$TS" "$DROPIN"; else rm -f "$DROPIN"; fi
}
trap 'restore' ERR

# 1) 기존 www:80 블록에 https 이동 추가 (이미 있으면 건너뜀). .well-known 은 인증서 갱신용으로 제외
if ! grep -q "$MARK" "$VHOSTS"; then
  awk -v mark="$MARK" '
    /ServerName[ \t]+www\.dndcomms\.co\.kr[ \t]*$/ && !done {print; print "    " mark; print "    RedirectMatch permanent ^/(?!\\.well-known/)(.*)$ https://www.dndcomms.co.kr/$1"; done=1; next}
    {print}' "$VHOSTS" > "$VHOSTS.new"
  grep -q "$MARK" "$VHOSTS.new" || { echo "www.dndcomms.co.kr ServerName 줄을 찾지 못했습니다." >&2; rm -f "$VHOSTS.new"; false; }
  cat "$VHOSTS.new" > "$VHOSTS"; rm -f "$VHOSTS.new"
fi

# 2) 별도 파일에 dndcomms 전용 가상호스트 추가
cat > "$DROPIN" <<CONFEOF
# dndcomms.co.kr HTTPS (enable-https.sh 가 생성)
<VirtualHost *:80>
    ServerName dndcomms.co.kr
    RedirectMatch permanent ^/(?!\.well-known/)(.*)\$ https://www.dndcomms.co.kr/\$1
    DocumentRoot "$ROOT"
    ErrorLog "logs/dndcomms.co.kr-error.log"
</VirtualHost>

<IfModule mod_ssl.c>
<VirtualHost *:443>
    ServerAdmin jason@dndcomms.co.kr
    ServerName www.dndcomms.co.kr
    DocumentRoot "$ROOT"
    DirectoryIndex index.html index.php
    ErrorLog "logs/www.dndcomms.co.kr-error.log"
    CustomLog "logs/www.dndcomms.co.kr" "%h %l %u %t \"%r\" %>s %b"
    ErrorDocument 403 /error.html
    ErrorDocument 404 /error.html
    ErrorDocument 500 /error.html
    SSLEngine on
    SSLCertificateFile $LIVE/fullchain.pem
    SSLCertificateKeyFile $LIVE/privkey.pem
    IncludeOptional /etc/letsencrypt/options-ssl-apache.conf
    <Directory "$ROOT">
        Options -Indexes +FollowSymLinks
        AllowOverride All
        Require all granted
    </Directory>
    <DirectoryMatch "^$ROOT/(\.git|deploy)(/|\$)">
        Require all denied
    </DirectoryMatch>
</VirtualHost>

<VirtualHost *:443>
    ServerName dndcomms.co.kr
    RedirectMatch permanent ^/(.*)\$ https://www.dndcomms.co.kr/\$1
    SSLEngine on
    SSLCertificateFile $LIVE/fullchain.pem
    SSLCertificateKeyFile $LIVE/privkey.pem
    IncludeOptional /etc/letsencrypt/options-ssl-apache.conf
    ErrorLog "logs/dndcomms.co.kr-error.log"
</VirtualHost>
</IfModule>
CONFEOF

# 3) 문법 검사 후에만 적용
$HTTPD_TEST
trap - ERR
$RELOAD
echo "적용 완료. 확인: curl -sI https://www.dndcomms.co.kr | head -n 1"
echo "백업: $VHOSTS.bak.$TS"
