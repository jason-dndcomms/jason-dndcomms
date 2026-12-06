# 서버 배포 (Rocky Linux + Apache 2.4)

저장소 루트가 곧 웹 루트입니다: `/project/www.dndcomms.co.kr/` 에서 직접 `git pull` 합니다.

| 용도 | 명령 (서버에서 root) |
|---|---|
| 최초 1회 (웹 루트가 비어 있어야 함) | `git clone https://github.com/jason-dndcomms/jason-dndcomms.git /project/www.dndcomms.co.kr` 후 `bash /project/www.dndcomms.co.kr/deploy/deploy.sh` |
| 업데이트 | `bash /project/www.dndcomms.co.kr/deploy/deploy.sh` |
| HTTPS | `EMAIL=jason@dndcomms.co.kr bash /project/www.dndcomms.co.kr/deploy/setup-https.sh` |

- `.git` 과 `deploy/` 는 `.htaccess` 와 가상호스트 설정으로 외부 접근을 막습니다.
- 서버에서 파일을 직접 고치면 `git pull` 이 막히니, 수정은 저장소에서 하세요.
- 저장소가 비공개라면 읽기 전용 deploy key 또는 토큰이 필요합니다.
