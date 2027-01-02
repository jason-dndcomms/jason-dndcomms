# 서버 배포 (Rocky Linux + Apache 2.4)

저장소 루트가 곧 웹 루트입니다: `/project/www.dndcomms.co.kr/` 에서 직접 `git pull` 합니다.

| 용도 | 명령 (서버에서 root) |
|---|---|
| 최초 1회 (웹 루트가 비어 있어야 함) | `git clone https://github.com/jason-dndcomms/jason-dndcomms.git /project/www.dndcomms.co.kr` 후 `bash /project/www.dndcomms.co.kr/deploy/deploy.sh` |
| 업데이트 | `bash /project/www.dndcomms.co.kr/deploy/deploy.sh` |
| HTTPS | `EMAIL=jason@dndcomms.co.kr bash /project/www.dndcomms.co.kr/deploy/setup-https.sh` |
| 보안 점검 (읽기 전용) | `bash /project/www.dndcomms.co.kr/deploy/security-check.sh` |

- `.git` 과 `deploy/` 는 `.htaccess` 와 가상호스트 설정으로 외부 접근을 막습니다.
- 서버에서 파일을 직접 고치면 `git pull` 이 막히니, 수정은 저장소에서 하세요.
- 저장소가 비공개라면 읽기 전용 deploy key 또는 토큰이 필요합니다.

## 문의 메일 (SMTP)
서버에 메일 서버가 없어서 `send_mail.php` 는 SMTP 계정으로 직접 발송합니다. 비밀번호는 저장소·웹 루트·`/project`(전체 쓰기 가능) 밖인 `/etc/dndcomms/` 에 둡니다.

```bash
sudo mkdir -p /etc/dndcomms && sudo chmod 750 /etc/dndcomms
sudo cp /project/www.dndcomms.co.kr/deploy/mail_config.example.php /etc/dndcomms/mail.php
sudo nano /etc/dndcomms/mail.php            # host / user / pass 등 입력
sudo chown root:nobody /etc/dndcomms /etc/dndcomms/mail.php   # nobody = PHP-FPM 실행 계정(서버에서 확인)
sudo chmod 640 /etc/dndcomms/mail.php
```

오류 원인은 `sudo tail /var/log/httpd/error_log` 의 `[send_mail]` 줄에서 확인합니다.

## 페이지 수정 방법
`index.html`, `about.html`, `products.html`, `support.html` 은 `deploy/tools/build.py` 로 생성합니다. 연혁·고객사·공지사항 내용은 이 파일 위쪽의 `HISTORY`, `CLIENTS`, `NOTICES` 목록을 고친 뒤 실행하세요.

```bash
python3 deploy/tools/build.py
```
