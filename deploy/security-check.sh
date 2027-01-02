#!/usr/bin/env bash
# 서버 보안 점검(읽기 전용). 설정과 파일을 바꾸지 않고, 비밀번호·키 값은 출력하지 않는다.
# 사용법(서버):  sudo bash /project/www.dndcomms.co.kr/deploy/security-check.sh
set -u
export LC_ALL=C.UTF-8 PATH="$PATH:/usr/local/sbin:/usr/sbin:/sbin"

PROJECT_DIR="${PROJECT_DIR:-/project}"
WEB_ROOT="${WEB_ROOT:-$PROJECT_DIR/www.dndcomms.co.kr}"
SITE="${SITE:-www.dndcomms.co.kr}"

bad=0; warn=0
head_() { printf '\n== %s\n' "$*"; }
ok()    { printf '  [정상] %s\n' "$*"; }
note()  { printf '  [확인] %s\n' "$*"; warn=$((warn+1)); }
risk()  { printf '  [위험] %s\n' "$*"; bad=$((bad+1)); }
have()  { command -v "$1" >/dev/null 2>&1; }
perm()  { stat -c '%U:%G %a' "$1" 2>/dev/null; }
# root 가 아닌 계정이 고칠 수 있으면 참(root 소유가 아니거나, 그룹·기타 쓰기 허용)
loose() { [ -e "$1" ] && [ -n "$(find -H "$1" -maxdepth 0 \( ! -user root -o -perm /022 \) 2>/dev/null)" ]; }
# .env 같은 파일에서 지정한 키의 값만 읽는다(source 하지 않는다)
val()   { grep -E "^$2=" "$1" 2>/dev/null | tail -n1 | cut -d= -f2- | tr -d "\"' \r"; }

[ "$(id -u)" -eq 0 ] || echo "주의: root 가 아니면 일부 항목을 확인하지 못합니다(sudo 로 실행하세요)."

head_ "1. 웹 루트 권한"
if [ -n "$(find "$PROJECT_DIR" -maxdepth 0 -perm -0002 ! -perm -1000 2>/dev/null)" ]; then
  risk "$PROJECT_DIR 를 누구나 바꿀 수 있습니다($(perm "$PROJECT_DIR")). 안의 사이트 폴더가 통째로 교체될 수 있습니다."
else
  ok "$PROJECT_DIR ($(perm "$PROJECT_DIR"))"
fi
if [ -d "$WEB_ROOT" ]; then
  n=$(find "$WEB_ROOT" \( ! -user root -o -perm /022 \) ! -type l 2>/dev/null | wc -l)
  [ "$n" -eq 0 ] && ok "홈페이지 파일은 root 만 고칠 수 있습니다." || risk "홈페이지에 root 아닌 계정이 고칠 수 있는 파일·폴더가 ${n}개 있습니다."
fi
ww=$(find "$PROJECT_DIR" -mindepth 1 -maxdepth 1 -type d -perm -0002 2>/dev/null | wc -l)
[ "$ww" -eq 0 ] && ok "누구나 쓸 수 있는 사이트 폴더 없음" || note "누구나 쓸 수 있는 사이트 폴더 ${ww}개 (find $PROJECT_DIR -maxdepth 1 -perm -0002)"

head_ "2. root 로 자동 실행되는 스크립트"
found=0
for f in /etc/crontab /etc/cron.d/* /var/spool/cron/root; do
  [ -f "$f" ] || continue
  if loose "$f"; then risk "cron 파일을 root 아닌 계정이 고칠 수 있습니다: $f"; fi
  # root 로 실행하는 줄에서 스크립트 경로를 뽑는다
  if [ "$f" = /var/spool/cron/root ]; then lines=$(grep -vE '^[[:space:]]*(#|$)' "$f")
  else lines=$(grep -vE '^[[:space:]]*(#|$)' "$f" | grep -E '^([^[:space:]]+[[:space:]]+){5}root[[:space:]]|^@[a-z]+[[:space:]]+root[[:space:]]'); fi
  for p in $(printf '%s\n' "$lines" | grep -oE "(/project|/home|/tmp|/var/www|/opt|/srv)/[A-Za-z0-9._/-]+"); do
    [ -f "$p" ] || continue
    d=$(dirname "$p")
    if loose "$p" || loose "$d" || loose "$(dirname "$d")"; then
      risk "root 가 실행하는 파일을 다른 계정이 바꿀 수 있습니다: $p ($(perm "$p"), 예약: $f)"; found=1
    fi
  done
done
for u in /etc/systemd/system/*.service; do
  [ -f "$u" ] || continue
  grep -qE '^User=' "$u" && ! grep -qE '^User=root' "$u" && continue
  for p in $(grep -E '^Exec' "$u" | grep -oE "(/project|/home|/tmp|/var/www|/opt|/srv)/[A-Za-z0-9._/-]+"); do
    if [ -f "$p" ] && { loose "$p" || loose "$(dirname "$p")"; }; then
      risk "root 서비스가 실행하는 파일을 다른 계정이 바꿀 수 있습니다: $p ($u)"; found=1
    fi
  done
done
[ "$found" -eq 0 ] && ok "cron·systemd 에서 위험한 root 실행 파일을 찾지 못했습니다."

head_ "3. 서비스 폴더(dndsaas, FranHub)"
apps=0
for env in "$PROJECT_DIR"/*.dndcomms.co.kr/.env "$PROJECT_DIR"/franhub.kr/platform/.env "$PROJECT_DIR"/stg.franhub.kr/platform/.env; do
  [ -f "$env" ] || continue
  apps=$((apps+1)); app=$(dirname "$env"); name=${app#"$PROJECT_DIR"/}
  [ -n "$(find "$env" -perm /007)" ] && risk "$name: .env 를 아무 계정이나 읽거나 쓸 수 있습니다($(perm "$env"))." || ok "$name: .env 권한 $(perm "$env")"
  [ "$(val "$env" APP_DEBUG)" = "true" ] && risk "$name: APP_DEBUG=true (오류 화면에 내부 정보가 보입니다)."
  [ "$(val "$env" SIGNUP_ENABLED)" = "true" ] && note "$name: 가입이 열려 있습니다(SIGNUP_ENABLED=true). 의도한 것인지 확인하세요."
  pool=$(stat -c %G "$app/storage" 2>/dev/null)
  if [ -n "$pool" ] && [ "$pool" != root ]; then
    for d in "$app" "$app/app" "$app/deploy" "$app/public" "$app/vendor" "$app/.git"; do
      [ -d "$d" ] && [ -n "$(find "$d" -maxdepth 0 -group "$pool" -perm -020)" ] && risk "$name: 웹앱 그룹($pool)이 코드 폴더를 고칠 수 있습니다: $d ($(perm "$d"))"
    done
  fi
done
[ "$apps" -eq 0 ] && echo "  (설치된 서비스 없음)"

head_ "4. 이심월드"
esw=$(find "$PROJECT_DIR" -maxdepth 4 -name esimworld.env -path '*/config/*' 2>/dev/null)
[ -n "$esw" ] || echo "  (esimworld.env 를 찾지 못함)"
for env in $esw; do
  [ "$(val "$env" FASTMOVE_VERIFY)" = "enforce" ] && ok "$env: 콜백 서명 검사 적용(enforce)" || risk "$env: FASTMOVE_VERIFY 가 enforce 가 아닙니다. 위조 콜백이 저장됩니다."
  [ "$(val "$env" ESW_SSL_VERIFY)" = "0" ] && risk "$env: ESW_SSL_VERIFY=0 (인증서 검사 꺼짐)"
  [ -n "$(find "$env" -perm /007)" ] && risk "$env: 아무 계정이나 읽거나 쓸 수 있습니다($(perm "$env"))." || ok "$env 권한 $(perm "$env")"
done

head_ "5. 홈페이지 외부 접근"
if have curl; then
  req() { curl -sk -m 10 --resolve "$SITE:443:127.0.0.1" "$@"; }
  for p in .git/config .git/HEAD CLAUDE.md deploy/deploy.sh deploy/security-check.sh .htaccess; do
    code=$(req -o /dev/null -w '%{http_code}' "https://$SITE/$p")
    case "$code" in 403|404) ok "/$p 차단($code)" ;; 000) note "/$p 확인 실패(접속 안 됨)" ;; *) risk "/$p 가 열립니다($code)." ;; esac
  done
  h=$(req -I "https://$SITE/")
  printf '%s' "$h" | grep -qi '^strict-transport-security' && ok "HSTS 적용" || note "HSTS 헤더 없음"
  printf '%s' "$h" | grep -qi '^server: .*/[0-9]' && note "서버 버전이 응답 헤더에 보입니다(ServerTokens Prod 권장)."
fi
if [ -f /etc/dndcomms/mail.php ]; then
  [ -n "$(find /etc/dndcomms/mail.php -perm /007)" ] && risk "메일 설정을 아무 계정이나 읽거나 쓸 수 있습니다($(perm /etc/dndcomms/mail.php))." || ok "메일 설정 권한 $(perm /etc/dndcomms/mail.php)"
fi

head_ "6. SSH"
if have sshd && cfg=$(sshd -T 2>/dev/null); then
  s() { printf '%s\n' "$cfg" | awk -v k="$1" '$1==k{print $2; exit}'; }
  [ "$(s permitrootlogin)" = "yes" ] && risk "root 가 비밀번호로 SSH 접속할 수 있습니다(PermitRootLogin yes)." || ok "PermitRootLogin $(s permitrootlogin)"
  [ "$(s passwordauthentication)" = "yes" ] && note "SSH 비밀번호 로그인이 켜져 있습니다(키 로그인만 권장)." || ok "SSH 비밀번호 로그인 꺼짐"
  [ "$(s permitemptypasswords)" = "yes" ] && risk "빈 비밀번호 로그인이 허용됩니다."
else
  note "SSH 설정을 읽지 못했습니다."
fi
u0=$(awk -F: '$3==0{print $1}' /etc/passwd | tr '\n' ' ')
[ "$u0" = "root " ] && ok "UID 0 계정은 root 뿐" || risk "UID 0 계정: $u0"

head_ "7. 방화벽과 침입 차단"
if have firewall-cmd && firewall-cmd --state >/dev/null 2>&1; then
  ok "firewalld 실행 중. 열린 서비스: $(firewall-cmd --list-services 2>/dev/null) / 포트: $(firewall-cmd --list-ports 2>/dev/null)"
else
  note "firewalld 가 꺼져 있거나 없습니다(외부 방화벽이 있는지 확인)."
fi
if have ss; then
  open=$(ss -tlnH | awk '{print $4}' | grep -vE '^(127\.|\[::1\])' | sed 's/.*://' | sort -un | tr '\n' ' ')
  echo "  외부에 열린 수신 포트: $open"
  for p in 3306 5432 6379 11211 27017 9200; do
    case " $open " in *" $p "*) note "DB·캐시 포트 $p 가 모든 주소에서 대기 중입니다(방화벽이나 bind 설정 확인)." ;; esac
  done
fi
have systemctl && { systemctl is-active --quiet fail2ban && ok "fail2ban 실행 중" || note "fail2ban 이 없거나 꺼져 있습니다(비밀번호 대입 차단)."; }

head_ "8. 업데이트와 SELinux"
if have dnf; then
  n=$(dnf -C -q updateinfo list security 2>/dev/null | grep -c . )
  [ "$n" -eq 0 ] && ok "캐시 기준 밀린 보안 업데이트 없음" || note "밀린 보안 업데이트 ${n}건(dnf updateinfo list security)."
  have systemctl && { systemctl is-enabled --quiet dnf-automatic.timer 2>/dev/null || systemctl is-enabled --quiet dnf-automatic-install.timer 2>/dev/null; } && ok "자동 업데이트 설정됨" || note "자동 보안 업데이트(dnf-automatic)가 꺼져 있습니다."
fi
have getenforce && { [ "$(getenforce)" = "Enforcing" ] && ok "SELinux Enforcing" || note "SELinux $(getenforce)"; }

head_ "9. 백업"
if [ -d /var/backups/dnd ] || [ -d "$PROJECT_DIR/backups" ]; then
  for d in /var/backups/dnd "$PROJECT_DIR/backups"; do
    [ -d "$d" ] || continue
    recent=$(find "$d" -type f -name '*.gz' -mtime -2 2>/dev/null | wc -l)
    [ "$recent" -gt 0 ] && ok "$d: 최근 2일 백업 ${recent}개" || note "$d: 최근 2일 안의 백업이 없습니다."
    [ -n "$(find "$d" -type f -name '*.gz' -perm /004 -print -quit 2>/dev/null)" ] && risk "$d: 아무 계정이나 읽을 수 있는 백업 파일이 있습니다."
  done
else
  note "백업 폴더를 찾지 못했습니다."
fi

printf '\n점검 끝: 위험 %d건, 확인 필요 %d건\n' "$bad" "$warn"
