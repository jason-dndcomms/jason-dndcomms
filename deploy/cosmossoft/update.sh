#!/usr/bin/env bash
# 저장소를 pull 해서 코스모스소프트 /new 폴더를 갱신합니다.
# 사용법(서버, root):  bash update.sh 웹루트경로        (예: 웹루트에 new 폴더가 있는 경로)
# 저장소는 웹 루트 밖에 clone 해 두세요(.git 노출 방지).
set -euo pipefail
ROOT="${1:?웹루트 경로를 지정하세요: bash update.sh /경로}"
[ -d "$ROOT" ] || { echo "폴더가 없습니다: $ROOT" >&2; exit 1; }

# pull 로 이 스크립트가 바뀔 수 있으므로 전체를 한 번에 읽은 뒤 실행
main() {
  local src dst
  src="$(cd "$(dirname "$0")" && pwd)"
  dst="${ROOT%/}/new"
  git -C "$src" pull --ff-only
  mkdir -p "$dst/img"
  cp "$src"/{index.html,en.html,vn.html,style.css,main.js} "$dst/"
  cp "$src"/img/* "$dst/img/"
  echo "갱신 완료: $dst ($(git -C "$src" log -1 --format='%h %s'))"
}
main; exit
