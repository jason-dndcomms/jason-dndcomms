#!/usr/bin/env bash
# Apache(Rocky Linux) HTTPS 설정: 가상호스트 생성 + Let's Encrypt 인증서 + 자동 갱신
# 사용법(서버, root):  EMAIL=jason@dndcomms.co.kr bash setup-https.sh
# 사전 조건: dndcomms.co.kr 과 www.dndcomms.co.kr 의 A 레코드가 이 서버 IP를 가리킬 것
set -euo pipefail

DOMAIN="${DOMAIN:-dndcomms.co.kr}"
WWW="www.$DOMAIN"
WEB_ROOT="${WEB_ROOT:-/project/www.dndcomms.co.kr}"
EMAIL="${EMAIL:?EMAIL 환경변수를 지정하세요 (인증서 만료 알림용)}"
CONF=/etc/httpd/conf.d/dndcomms.conf

dnf install -y httpd mod_ssl epel-release
dnf install -y certbot python3-certbot-apache

# 이미 이 도메인의 가상호스트가 있으면 만들지 않음
if ! grep -rqs "ServerName[[:space:]]\+$WWW" /etc/httpd/conf /etc/httpd/conf.d --exclude='ssl.conf' --exclude='dndcomms-le-ssl.conf'; then
cat > "$CONF" <<CONFEOF
<VirtualHost *:80>
    ServerName $WWW
    ServerAlias $DOMAIN
    DocumentRoot $WEB_ROOT
    <Directory $WEB_ROOT>
        Options -Indexes +FollowSymLinks
        AllowOverride None
        Require all granted
    </Directory>
    <DirectoryMatch "^$WEB_ROOT/(\.git|deploy)(/|\$)">
        Require all denied
    </DirectoryMatch>
    ErrorLog  /var/log/httpd/dndcomms_error.log
    CustomLog /var/log/httpd/dndcomms_access.log combined
</VirtualHost>
CONFEOF
fi

firewall-cmd --permanent --add-service=http --add-service=https 2>/dev/null && firewall-cmd --reload || true
httpd -t
systemctl enable --now httpd
systemctl reload httpd

# 인증서 발급 + HTTP→HTTPS 자동 리다이렉트
certbot --apache --non-interactive --agree-tos -m "$EMAIL" --redirect -d "$WWW" -d "$DOMAIN"

# 자동 갱신 (하루 2회 점검, 갱신 시 httpd reload)
systemctl enable --now certbot-renew.timer 2>/dev/null || \
  echo '0 3,15 * * * root certbot renew -q --deploy-hook "systemctl reload httpd"' > /etc/cron.d/certbot-renew
certbot renew --dry-run
echo "HTTPS 설정 완료: https://$WWW"
