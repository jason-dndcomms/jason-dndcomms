#!/usr/bin/env bash
# 디앤디컴즈 홈페이지 배포: git pull 후 웹 루트로 동기화
# 사용법(서버, root):  bash /project/dndcomms-src/deploy/deploy.sh
#   최초 1회 설치:      bash deploy.sh init
set -euo pipefail

REPO_URL="${REPO_URL:-https://github.com/jason-dndcomms/jason-dndcomms.git}"
SRC_DIR="${SRC_DIR:-/project/dndcomms-src}"               # git 저장소가 놓이는 곳 (웹에서 접근 불가)
SITE_SUBDIR="${SITE_SUBDIR:-project/www.dndcomms.co.kr}"  # 저장소 안의 사이트 폴더
WEB_ROOT="${WEB_ROOT:-/project/www.dndcomms.co.kr}"       # Apache DocumentRoot
BRANCH="${BRANCH:-main}"
MARK="$WEB_ROOT/.dnd-deployed"

if [ "${1:-}" = "init" ]; then
  command -v git >/dev/null   || dnf install -y git
  command -v rsync >/dev/null || dnf install -y rsync
  if [ ! -d "$SRC_DIR/.git" ]; then
    mkdir -p "$(dirname "$SRC_DIR")"
    git clone --branch "$BRANCH" "$REPO_URL" "$SRC_DIR"
  fi
  mkdir -p "$WEB_ROOT"
  echo "초기 설치 완료. 이제 'bash $SRC_DIR/deploy/deploy.sh' 로 배포하세요."
  exit 0
fi

[ -d "$SRC_DIR/.git" ] || { echo "저장소가 없습니다. 먼저 init 을 실행하세요." >&2; exit 1; }
command -v rsync >/dev/null || dnf install -y rsync

# 웹 루트에 배포 이력이 없는데 파일이 있으면 중단(기존 파일 보호). 비웠다면 통과.
if [ ! -e "$MARK" ] && [ -n "$(ls -A "$WEB_ROOT" 2>/dev/null)" ] && [ "${FORCE:-0}" != "1" ]; then
  echo "중단: $WEB_ROOT 에 기존 파일이 있습니다. 비우거나 FORCE=1 로 실행하세요." >&2
  exit 1
fi

git -C "$SRC_DIR" fetch origin "$BRANCH"
git -C "$SRC_DIR" checkout "$BRANCH"
git -C "$SRC_DIR" pull --ff-only origin "$BRANCH"

mkdir -p "$WEB_ROOT"
# .well-known 은 HTTPS 인증서 갱신에 필요하므로 지우지 않음
rsync -a --delete --exclude='.well-known' --exclude='.dnd-deployed' "$SRC_DIR/$SITE_SUBDIR/" "$WEB_ROOT/"
date '+%F %T' > "$MARK"

# Apache 소유자/권한/SELinux
if id apache >/dev/null 2>&1; then chown -R apache:apache "$WEB_ROOT"; fi
find "$WEB_ROOT" -type d -exec chmod 755 {} + ; find "$WEB_ROOT" -type f -exec chmod 644 {} +
if command -v restorecon >/dev/null && [ "$(getenforce 2>/dev/null || echo Disabled)" != "Disabled" ]; then
  chcon -R -t httpd_sys_content_t "$WEB_ROOT" || true
  setsebool -P httpd_can_sendmail 1 || true
fi
echo "배포 완료: $(git -C "$SRC_DIR" log -1 --format='%h %s')"
