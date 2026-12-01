<?php
header('Content-Type: application/json');
try {
    $host = getenv('MYSQLHOST');
    $port = getenv('MYSQLPORT') ?: '3306';
    $database = getenv('MYSQLDATABASE');
    $user = getenv('MYSQLUSER');
    $password = getenv('MYSQLPASSWORD');

    $pdo = new PDO(
        "mysql:host=$host;port=$port;dbname=$database;charset=utf8mb4",
        $user,
        $password
    );

    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode([
        'status' => 'error',
        'message' => 'Koneksi database gagal.'
    ]);
    exit;
}

$action = $_GET['action'] ?? '';

if ($action === 'get_rooms') {
    $stmt = $pdo->query("SELECT * FROM rooms WHERE is_private = 0 AND status = 'waiting' ORDER BY created_at DESC");
    echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));

} elseif ($action === 'create_room') {
    $data = json_decode(file_get_contents('php://input'), true);
    $maxPlayers = (int)($data['max_players'] ?? 0);
$totalRounds = (int)($data['total_rounds'] ?? 0);

if ($maxPlayers < 2 || $maxPlayers > 6) {
    echo json_encode([
        'status' => 'error',
        'message' => 'Jumlah player harus antara 2 sampai 6.'
    ]);
    exit;
}

if (!in_array($totalRounds, [3, 5], true)) {
    echo json_encode([
        'status' => 'error',
        'message' => 'Pilihan ronde tidak valid.'
    ]);
    exit;
}

if ($maxPlayers >= 5 && $totalRounds !== 5) {
    echo json_encode([
        'status' => 'error',
        'message' => 'Room dengan 5 atau 6 player harus menggunakan 5 ronde.'
    ]);
    exit;
}
    $code = strtoupper(substr(md5(uniqid(mt_rand(), true)), 0, 6));
    
    $stmt = $pdo->prepare("INSERT INTO rooms (room_code, room_name, host_name, category, total_rounds, is_private, max_players) VALUES (?, ?, ?, ?, ?, ?, ?)");
    $stmt->execute([
        $code,
        $data['room_name'],
        $data['host_name'],
        $data['category'],
        $totalRounds,
(int)$data['is_private'],
$maxPlayers
    ]);
    
    echo json_encode(['status' => 'ok', 'room_code' => $code]);

} elseif ($action === 'check_room') {
    $code = strtoupper(trim($_GET['code'] ?? ''));
    $stmt = $pdo->prepare("SELECT * FROM rooms WHERE room_code = ? AND status = 'waiting'");
    $stmt->execute([$code]);
    $room = $stmt->fetch(PDO::FETCH_ASSOC);
    
    if ($room) {
        echo json_encode(['status' => 'ok', 'room' => $room]);
    } else {
        echo json_encode(['status' => 'error', 'message' => 'Room tidak ditemukan atau game sudah dimulai!']);
    }

} elseif ($action === 'get_leaderboard') {
    $stmt = $pdo->query("SELECT username, total_points, total_wins, games_played FROM leaderboard ORDER BY total_points DESC, total_wins DESC LIMIT 20");
    echo json_encode($stmt->fetchAll(PDO::FETCH_ASSOC));
}
?>
