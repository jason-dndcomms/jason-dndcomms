<?php
// 이 파일을 서버의 /etc/dndcomms/mail.php 로 복사해 값을 채우세요. (저장소/웹 루트 밖, 비밀번호 포함)
//   sudo mkdir -p /etc/dndcomms && sudo chmod 750 /etc/dndcomms
//   sudo cp deploy/mail_config.example.php /etc/dndcomms/mail.php
//   sudo chown root:nobody /etc/dndcomms /etc/dndcomms/mail.php   (nobody = 이 사이트 PHP-FPM 실행 계정)
//   sudo chmod 640 /etc/dndcomms/mail.php
return [
    'host'   => 'smtp.example.com',        // 메일 서비스의 SMTP 서버 주소
    'port'   => 465,                       // 465(ssl) 또는 587(tls)
    'secure' => 'ssl',                     // 'ssl' | 'tls'
    'user'   => 'jason@dndcomms.co.kr',    // SMTP 로그인 계정
    'pass'   => '비밀번호 또는 앱 비밀번호',
    'from'   => 'jason@dndcomms.co.kr',    // 보내는 주소 (보통 로그인 계정과 같아야 함)
    'to'     => 'jason@dndcomms.co.kr',    // 문의를 받을 주소
];
