<?php
// 문의 폼 → 이메일 발송 (SMTP 직접 연결, 외부 라이브러리 불필요)
// SMTP 접속 정보는 저장소 밖 설정 파일에 둔다: /etc/dndcomms/mail.php (mail_config.example.php 참고)
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
mb_internal_encoding('UTF-8');

const CONFIG_PATH = '/etc/dndcomms/mail.php';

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

/** SMTP 한 줄/여러 줄 응답을 읽어 [코드, 전체문자열] 반환 */
function smtp_read($fp): array {
    $all = '';
    while (($line = fgets($fp, 1024)) !== false) {
        $all .= $line;
        if (strlen($line) < 4 || $line[3] === ' ') break;
    }
    return [(int)substr($all, 0, 3), trim($all)];
}
function smtp_cmd($fp, string $cmd, array $okCodes, ?string $label = null): string {
    fwrite($fp, $cmd . "\r\n");
    [$code, $resp] = smtp_read($fp);
    // 로그에는 명령 이름만 남긴다 (인증 단계의 계정/비밀번호가 base64 로 노출되지 않게 label 사용)
    if (!in_array($code, $okCodes, true)) throw new RuntimeException("SMTP '" . ($label ?? strtok($cmd, ' ')) . "' 실패: $resp");
    return $resp;
}

function smtp_send(array $c, string $to, string $replyTo, string $subject, string $body): void {
    $secure = $c['secure'] ?? 'ssl';           // ssl(465) | tls(587, STARTTLS) | none(테스트용)
    $host   = $c['host']; $port = (int)$c['port'];
    $ctx = stream_context_create(['ssl' => ['verify_peer' => true, 'verify_peer_name' => true]]);
    $fp = @stream_socket_client(($secure === 'ssl' ? 'ssl://' : 'tcp://') . "$host:$port", $en, $es, 15, STREAM_CLIENT_CONNECT, $ctx);
    if (!$fp) throw new RuntimeException("SMTP 연결 실패($host:$port): $es");
    stream_set_timeout($fp, 20);
    try {
        [$code, $resp] = smtp_read($fp);
        if ($code !== 220) throw new RuntimeException("SMTP 인사 실패: $resp");
        $me = 'www.dndcomms.co.kr';
        smtp_cmd($fp, "EHLO $me", [250]);
        if ($secure === 'tls') {
            smtp_cmd($fp, 'STARTTLS', [220]);
            if (!stream_socket_enable_crypto($fp, true, STREAM_CRYPTO_METHOD_TLS_CLIENT)) throw new RuntimeException('STARTTLS 실패');
            smtp_cmd($fp, "EHLO $me", [250]);
        }
        if (!empty($c['user'])) {
            smtp_cmd($fp, 'AUTH LOGIN', [334]);
            smtp_cmd($fp, base64_encode($c['user']), [334], 'AUTH 계정');
            smtp_cmd($fp, base64_encode($c['pass']), [235], 'AUTH 비밀번호(SMTP 키)');
        }
        smtp_cmd($fp, 'MAIL FROM:<' . $c['from'] . '>', [250]);
        smtp_cmd($fp, 'RCPT TO:<' . $to . '>', [250, 251]);
        smtp_cmd($fp, 'DATA', [354]);

        $headers = [
            'Date: ' . date('r'),
            'From: ' . mb_encode_mimeheader('디앤디컴즈 홈페이지', 'UTF-8') . ' <' . $c['from'] . '>',
            'To: <' . $to . '>',
            'Reply-To: ' . $replyTo,
            'Subject: ' . mb_encode_mimeheader($subject, 'UTF-8'),
            'Message-ID: <' . bin2hex(random_bytes(12)) . '@dndcomms.co.kr>',
            'MIME-Version: 1.0',
            'Content-Type: text/plain; charset=UTF-8',
            'Content-Transfer-Encoding: base64',
        ];
        $data = implode("\r\n", $headers) . "\r\n\r\n" . chunk_split(base64_encode($body), 76, "\r\n");
        fwrite($fp, $data . ".\r\n");
        [$code, $resp] = smtp_read($fp);
        if ($code !== 250) throw new RuntimeException("SMTP 전송 거부: $resp");
        @fwrite($fp, "QUIT\r\n");
    } finally {
        fclose($fp);
    }
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') out(false, '잘못된 요청입니다.', 405);
if (clean('_honey', 50) !== '') out(true, '접수되었습니다.'); // 스팸봇은 성공처럼 응답
// 봇 방지 1: 폼을 연 뒤 3초 안에 제출했거나, 소요시간 값이 없으면(JS 미실행) 봇으로 보고 조용히 버린다
$elapsed = (int)clean('_t', 20);
if ($elapsed < 3000) out(true, '접수되었습니다.');

$name  = oneLine(clean('name', 100));
$email = oneLine(clean('email', 150));
$tel   = oneLine(clean('tel', 50));
$type  = oneLine(clean('type', 50));
$msg   = clean('msg', 5000);

if ($name === '' || $msg === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    out(false, '필수 항목을 올바르게 입력해 주세요.', 422);
}

$cfgPath = getenv('DND_MAIL_CONFIG') ?: CONFIG_PATH;
$cfg = is_readable($cfgPath) ? require $cfgPath : null;
if (!is_array($cfg) || empty($cfg['host']) || empty($cfg['from']) || empty($cfg['to'])) {
    error_log('[send_mail] 설정 파일이 없거나 올바르지 않습니다: ' . $cfgPath);
    out(false, '메일 설정이 아직 완료되지 않았습니다. jason@dndcomms.co.kr 로 직접 보내 주세요.', 500);
}

// 봇 방지 2: 문의 내용에 링크가 3개 이상이면 거절 (실제 문의에는 링크가 거의 없음)
if (preg_match_all('~(https?://|www\\.)~i', $name . ' ' . $msg) >= 3) {
    out(false, '링크는 2개까지만 넣을 수 있습니다. 링크를 줄이거나 메일로 보내 주세요.', 422);
}

// 도배 방지: 같은 IP 30초 1회, 하루 5회, 전체 하루 100회. 잠금을 걸고 세어 동시 요청으로 넘지 못하게 한다
$ip   = $_SERVER['REMOTE_ADDR'] ?? 'unknown';
$fh   = @fopen(sys_get_temp_dir() . '/dnd_contact_rate', 'c+');
if (!$fh || !flock($fh, LOCK_EX)) out(false, '잠시 후 다시 시도해 주세요.', 429);
$day  = date('Ymd');
$rate = json_decode((string)stream_get_contents($fh), true);
if (!is_array($rate) || ($rate['day'] ?? '') !== $day) $rate = ['day' => $day, 'total' => 0, 'ip' => []];
$key  = md5($ip);
[$n, $last] = $rate['ip'][$key] ?? [0, 0];
if ($n >= 5) out(false, '오늘 접수 가능한 횟수를 초과했습니다. 내일 다시 시도하거나 jason@dndcomms.co.kr 로 보내 주세요.', 429);
if ($rate['total'] >= 100) out(false, '지금은 접수할 수 없습니다. jason@dndcomms.co.kr 로 직접 보내 주세요.', 429);
if (time() - $last < 30) out(false, '잠시 후 다시 시도해 주세요.', 429);
$rate['total']++;
$rate['ip'][$key] = [$n + 1, time()];
ftruncate($fh, 0); rewind($fh); fwrite($fh, json_encode($rate)); fclose($fh);

$subject = '[디앤디컴즈 홈페이지] 새 문의 - ' . $name;
$body = "회사/성함: $name\r\n이메일: $email\r\n연락처: $tel\r\n문의 유형: $type\r\n"
      . 'IP: ' . $ip . "\r\n접수 시각: " . date('Y-m-d H:i:s') . "\r\n\r\n[문의 내용]\r\n" . str_replace("\n", "\r\n", $msg) . "\r\n";

try {
    smtp_send($cfg, $cfg['to'], $email, $subject, $body);
} catch (Throwable $e) {
    error_log('[send_mail] ' . $e->getMessage());   // 상세 원인은 Apache error_log 에만 기록
    out(false, '메일 발송에 실패했습니다. jason@dndcomms.co.kr 로 직접 보내 주세요.', 500);
}
out(true, '문의가 접수되었습니다. 빠르게 연락드리겠습니다.');
