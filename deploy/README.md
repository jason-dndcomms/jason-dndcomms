# 서버 배포 (Rocky Linux + Apache 2.4)

| 용도 | 명령 (서버에서 root) |
|---|---|
| 최초 1회 | `bash deploy.sh init` (저장소를 `/project/dndcomms-src` 에 클론) |
| 배포/업데이트 | `bash /project/dndcomms-src/deploy/deploy.sh` (git pull → `/project/www.dndcomms.co.kr` 동기화) |
| HTTPS | `EMAIL=jason@dndcomms.co.kr bash /project/dndcomms-src/deploy/setup-https.sh` |

- `.git` 은 웹 루트 밖(`/project/dndcomms-src`)에 있어 외부에서 접근할 수 없습니다.
- 웹 루트에 기존 파일이 있고 배포 이력이 없으면 안전을 위해 중단합니다(`FORCE=1` 로 무시 가능).
- 저장소가 비공개라면 읽기 전용 deploy key 또는 토큰이 필요합니다.
