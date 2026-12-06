#!/usr/bin/env bash
# 디앤디컴즈 홈페이지 배포: 웹 루트에서 직접 git pull
#   최초 1회: git clone <저장소> /project/www.dndcomms.co.kr  (폴더가 비어 있어야 함)
#   배포/업데이트(서버, root): bash /project/www.dndcomms.co.kr/deploy/deploy.sh
set -euo pipefail

WEB_ROOT="${WEB_ROOT:-/project/www.dndcomms.co.kr}"
BRANCH="${BRANCH:-main}"

fix_perms() {
  if id apache >/dev/null 2>&1; then chown -R apache:apache "$WEB_ROOT"; fi
  find "$WEB_ROOT" -path "$WEB_ROOT/.git" -prune -o -type d -exec chmod 755 {} +
  find "$WEB_ROOT" -path "$WEB_ROOT/.git" -prune -o -type f -exec chmod 644 {} +
  chmod 755 "$WEB_ROOT"/deploy/*.sh
  if command -v getenforce >/dev/null && [ "$(getenforce)" != "Disabled" ]; then
    chcon -R -t httpd_sys_content_t "$WEB_ROOT" || true
    setsebool -P httpd_can_sendmail 1 || true
  fi
}

[ -d "$WEB_ROOT/.git" ] || { echo "저장소가 없습니다. 먼저 git clone 으로 $WEB_ROOT 에 받으세요." >&2; exit 1; }
git config --global --add safe.directory "$WEB_ROOT" 2>/dev/null || true
# 권한(chmod) 변경은 수정으로 보지 않음
git -C "$WEB_ROOT" config core.fileMode false
if [ -n "$(git -C "$WEB_ROOT" status --porcelain --untracked-files=no)" ]; then
  echo "중단: 서버에서 직접 수정된 파일이 있습니다. 확인 후 정리하세요(git -C $WEB_ROOT status)." >&2; exit 1
fi
git -C "$WEB_ROOT" pull --ff-only origin "$BRANCH"
fix_perms
echo "배포 완료: $(git -C "$WEB_ROOT" log -1 --format='%h %s')"
