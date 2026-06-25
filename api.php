<?php
declare(strict_types=1);

session_start();
header('Content-Type: application/json; charset=utf-8');

require_once __DIR__ . '/src/Database.php';
require_once __DIR__ . '/src/Auth.php';
require_once __DIR__ . '/src/BookController.php';

$db = Database::connect();
$auth = new Auth($db);
$books = new BookController($db);

$action = $_GET['action'] ?? '';
$method = $_SERVER['REQUEST_METHOD'];
$input = json_decode(file_get_contents('php://input'), true) ?: [];

try {
    if ($action === 'register' && $method === 'POST') {
        echo json_encode($auth->register($input));
        exit;
    }

    if ($action === 'login' && $method === 'POST') {
        echo json_encode($auth->login($input));
        exit;
    }

    if ($action === 'logout' && $method === 'POST') {
        session_destroy();
        echo json_encode(['success' => true, 'message' => 'Logout berhasil.']);
        exit;
    }

    if ($action === 'session' && $method === 'GET') {
        echo json_encode(['authenticated' => isset($_SESSION['user_id'])]);
        exit;
    }

    if (!isset($_SESSION['user_id'])) {
        http_response_code(401);
        echo json_encode(['success' => false, 'message' => 'Silakan login terlebih dahulu.']);
        exit;
    }

    if ($action === 'books' && $method === 'GET') {
        echo json_encode($books->index((int) $_SESSION['user_id']));
        exit;
    }

    if ($action === 'books' && $method === 'POST') {
        echo json_encode($books->store((int) $_SESSION['user_id'], $input));
        exit;
    }

    if ($action === 'books' && $method === 'PUT') {
        echo json_encode($books->update((int) $_SESSION['user_id'], $input));
        exit;
    }

    if ($action === 'books' && $method === 'DELETE') {
        echo json_encode($books->destroy((int) $_SESSION['user_id'], $input));
        exit;
    }

    http_response_code(404);
    echo json_encode(['success' => false, 'message' => 'Endpoint tidak ditemukan.']);
} catch (Throwable $error) {
    http_response_code(500);
    echo json_encode(['success' => false, 'message' => $error->getMessage()]);
}
