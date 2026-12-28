#!/usr/bin/env bash
# cosmossoft.co.kr HTTPS 적용 (Rocky Linux + Apache). 다른 사이트 설정은 건드리지 않습니다.
# 사용법(서버, root):  bash enable-ssl.sh
#   EMAIL=주소 를 앞에 붙이면 Let's Encrypt 계정 연락처로 등록합니다(선택).
#   REDIRECT=0 을 앞에 붙이면 http -> https 자동 이동 없이 https 만 켭니다.
set -euo pipefail

APEX="${APEX:-cosmossoft.co.kr}"
WWW="www.$APEX"
EMAIL="${EMAIL:-}"
REDIRECT="${REDIRECT:-1}"
CONF_DIRS="${CONF_DIRS:-/etc/httpd/conf /etc/httpd/conf.d}"
DROPIN="${DROPIN:-/etc/httpd/conf.d/zz-cosmossoft-ssl.conf}"
LIVE="${LIVE:-/etc/letsencrypt/live/$WWW}"
CERTBOT="${CERTBOT:-certbot}"
HTTPD_TEST="${HTTPD_TEST:-httpd -t}"
RELOAD="${RELOAD:-systemctl reload httpd}"
MARK="# cosmossoft-https-redirect"

# 이름($1)을 가진 :80 VirtualHost 를 찾아 "파일 시작줄 끝줄" 출력
find_vhost() {
  local f d
  for d in $CONF_DIRS; do
    for f in "$d"/*.conf; do
      [ -f "$f" ] && [ "$f" != "$DROPIN" ] || continue
      awk -v n="$1" -v f="$f" '
        { l=tolower($0); sub(/\r$/,"",l); c=split(l,w) }
        w[1]=="<virtualhost" && l ~ /:80[ >]/ { on=1; s=NR; hit=0 }
        on && (w[1]=="servername" || w[1]=="serveralias") { for(i=2;i<=c;i++){x=w[i]; sub(/:80$/,"",x); if(x==n) hit=1} }
        on && w[1]=="</virtualhost>" { if(hit){print f, s, NR; exit} on=0 }' "$f"
    done
  done | head -n 1
}
block() { sed -n "$2,$3p" "$1" | tr -d '\r'; }
docroot() { block "$@" | awk 'tolower($1)=="documentroot"{gsub(/"/,"",$2); print $2; exit}'; }

read -r WF WS WE <<<"$(find_vhost "$WWW")" || true
[ -n "${WF:-}" ] || { echo "$WWW 의 :80 VirtualHost 를 찾지 못했습니다. 'httpd -S' 결과를 확인해 주세요." >&2; exit 1; }
WROOT="$(docroot "$WF" "$WS" "$WE")"
AF=""; read -r AF AS AE <<<"$(find_vhost "$APEX")" || true
AROOT=""; [ -n "$AF" ] && AROOT="$(docroot "$AF" "$AS" "$AE")"
echo "$WWW -> $WF ($WROOT)"
[ -n "$AF" ] && echo "$APEX -> $AF ($AROOT)" || echo "$APEX 설정이 없어 $WWW 만 적용합니다."

# 1) 인증서 발급 (사이트를 멈추지 않는 webroot 방식)
command -v "$CERTBOT" >/dev/null || dnf install -y epel-release certbot mod_ssl
ARGS=(-w "$WROOT" -d "$WWW")
[ -n "$AF" ] && ARGS+=(-w "$AROOT" -d "$APEX")
if [ -n "$EMAIL" ]; then CONTACT=(-m "$EMAIL"); else CONTACT=(--register-unsafely-without-email); fi
"$CERTBOT" certonly --webroot --non-interactive --agree-tos "${CONTACT[@]}" --cert-name "$WWW" \
  --expand --keep-until-expiring --deploy-hook "systemctl reload httpd" "${ARGS[@]}"
[ -f "$LIVE/fullchain.pem" ] || { echo "인증서가 없습니다: $LIVE" >&2; exit 1; }

# 2) 백업 후 설정. 실패하면 원복
TS=$(date +%Y%m%d%H%M%S)
cp -a "$WF" "$WF.bak.$TS"
if [ -n "$AF" ] && [ "$AF" != "$WF" ]; then cp -a "$AF" "$AF.bak.$TS"; fi
[ -f "$DROPIN" ] && cp -a "$DROPIN" "$DROPIN.bak.$TS" || true
restore() {
  echo "오류: 원래 설정으로 되돌립니다." >&2
  cp -a "$WF.bak.$TS" "$WF"
  if [ -f "$AF.bak.$TS" ]; then cp -a "$AF.bak.$TS" "$AF"; fi
  if [ -f "$DROPIN.bak.$TS" ]; then cp -a "$DROPIN.bak.$TS" "$DROPIN"; else rm -f "$DROPIN"; fi
}
trap restore ERR

# 443: 기존 www :80 블록을 그대로 복사해 SSL 만 추가 (PHP 등 설정 유지)
{
  echo "# $APEX HTTPS (enable-ssl.sh 가 생성)"
  echo "<IfModule mod_ssl.c>"
  block "$WF" "$WS" "$WE" | sed -e "/$MARK/,+1d" -e 's/^\([ \t]*<VirtualHost[^>]*\):80\([ >]\)/\1:443\2/I' -e '/<\/VirtualHost>/Id'
  echo "    SSLEngine on"
  echo "    SSLCertificateFile $LIVE/fullchain.pem"
  echo "    SSLCertificateKeyFile $LIVE/privkey.pem"
  echo "    IncludeOptional /etc/letsencrypt/options-ssl-apache.conf"
  echo "</VirtualHost>"
  if [ -n "$AF" ] && [ "$AF $AS" != "$WF $WS" ]; then
    cat <<CONFEOF
<VirtualHost *:443>
    ServerName $APEX
    RedirectMatch permanent ^/(.*)\$ https://$WWW/\$1
    SSLEngine on
    SSLCertificateFile $LIVE/fullchain.pem
    SSLCertificateKeyFile $LIVE/privkey.pem
    IncludeOptional /etc/letsencrypt/options-ssl-apache.conf
</VirtualHost>
CONFEOF
  fi
  echo "</IfModule>"
} > "$DROPIN"

# 80: https 로 이동 (.well-known 은 인증서 갱신용으로 제외)
add_redirect() {  # 파일 끝줄
  grep -n . "$1" >/dev/null
  if ! sed -n "$2p" "$1" | grep -qi '</VirtualHost>'; then echo "설정 위치가 어긋났습니다: $1" >&2; return 1; fi
  awk -v e="$2" -v m="$MARK" -v to="https://$WWW/\$1" '
    NR==e { print "    " m; print "    RedirectMatch permanent ^/(?!\\.well-known/)(.*)$ " to }
    {print}' "$1" > "$1.new"
  cat "$1.new" > "$1"; rm -f "$1.new"
}
if [ "$REDIRECT" = 1 ]; then
  # 같은 파일이면 아래쪽 블록부터 고쳐야 줄 번호가 어긋나지 않음
  TARGETS="$WF $WS $WE"
  if [ -n "$AF" ] && [ "$AF $AS" != "$WF $WS" ]; then TARGETS="$TARGETS"$'\n'"$AF $AS $AE"; fi
  while read -r f s e; do
    block "$f" "$s" "$e" | grep -q "$MARK" || add_redirect "$f" "$e"
  done <<<"$(sort -k1,1 -k2,2nr <<<"$TARGETS")"
fi

$HTTPD_TEST
$RELOAD
trap - ERR
echo "적용 완료: https://$WWW   (백업: *.bak.$TS)"
