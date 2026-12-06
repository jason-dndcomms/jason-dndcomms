<?php
// 문의 폼 → 이메일 발송 (PHP mail)
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
mb_internal_encoding('UTF-8');

const TO_EMAIL   = 'jason@dndcomms.co.kr';
const FROM_EMAIL = 'noreply@dndcomms.co.kr'; // 도메인과 같은 발신 주소 (스팸 분류 방지)

function out(bool $ok, string $msg, int $code = 200): void {
    http_response_code($code);
    echo json_encode(['ok' => $ok, 'message' => $msg], JSON_UNESCAPED_UNICODE);
    exit;
}
function clean(string $k, int $max): string {
    $v = trim((string)($_POST[$k] ?? ''));
    $v = str_replace(["\r", "\0"], '', $v);
    return mb_substr($v, 0, $max);
}
function oneLine(string $s): string { return trim(preg_replace('/[\r\n]+/', ' ', $s)); }

if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(false, '잘못된 요청입니다.', 405);
if (clean('_honey', 50) !== '') out(true, '접수되었습니다.'); // 스팸봇은 성공처럼 응답

$name  = oneLine(clean('name', 100));
$email = oneLine(clean('email', 150));
$tel   = oneLine(clean('tel', 50));
$type  = oneLine(clean('type', 50));
$msg   = clean('msg', 5000);

if ($name === '' || $msg === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    out(false, '필수 항목을 올바르게 입력해 주세요.', 422);
}

// 간단한 도배 방지: 같은 IP 30초 1회
$ip   = $_SERVER['REMOTE_ADDR'] ?? 'unknown';
$lock = sys_get_temp_dir() . '/dnd_contact_' . md5($ip);
if (is_file($lock) && time() - (int)filemtime($lock) < 30) out(false, '잠시 후 다시 시도해 주세요.', 429);
@touch($lock);

$subject = '[디앤디컴즈 홈페이지] 새 문의 - ' . $name;
$body = "회사/성함: $name\r\n이메일: $email\r\n연락처: $tel\r\n문의 유형: $type\r\n"
      . "접수 시각: " . date('Y-m-d H:i:s') . "\r\nIP: $ip\r\n\r\n[문의 내용]\r\n" . str_replace("\n", "\r\n", $msg) . "\r\n";

$headers = [
    'From: ' . mb_encode_mimeheader('디앤디컴즈 홈페이지', 'UTF-8') . ' <' . FROM_EMAIL . '>',
    'Reply-To: ' . $email,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
];

$sent = mail(TO_EMAIL, mb_encode_mimeheader($subject, 'UTF-8'), $body, implode("\r\n", $headers), '-f' . FROM_EMAIL);
if (!$sent) { @unlink($lock); out(false, '메일 발송에 실패했습니다.', 500); }
out(true, '문의가 접수되었습니다. 빠르게 연락드리겠습니다.');
