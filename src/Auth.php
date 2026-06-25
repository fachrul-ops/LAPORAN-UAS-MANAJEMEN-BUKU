<?php
declare(strict_types=1);

final class Auth
{
    public function __construct(private PDO $db)
    {
    }

    public function register(array $input): array
    {
        $username = trim((string) ($input['username'] ?? ''));
        $password = (string) ($input['password'] ?? '');

        if (strlen($username) < 3 || strlen($password) < 4) {
            return ['success' => false, 'message' => 'Username minimal 3 karakter dan password minimal 4 karakter.'];
        }

        try {
            $statement = $this->db->prepare('INSERT INTO users (username, password) VALUES (:username, :password)');
            $statement->execute([
                ':username' => $username,
                ':password' => password_hash($password, PASSWORD_DEFAULT),
            ]);
        } catch (PDOException) {
            return ['success' => false, 'message' => 'Username sudah digunakan.'];
        }

        $_SESSION['user_id'] = (int) $this->db->lastInsertId();

        return ['success' => true, 'message' => 'Registrasi berhasil.'];
    }

    public function login(array $input): array
    {
        $username = trim((string) ($input['username'] ?? ''));
        $password = (string) ($input['password'] ?? '');

        $statement = $this->db->prepare('SELECT * FROM users WHERE username = :username LIMIT 1');
        $statement->execute([':username' => $username]);
        $user = $statement->fetch();

        if (!$user || !password_verify($password, $user['password'])) {
            return ['success' => false, 'message' => 'Username atau password salah.'];
        }

        $_SESSION['user_id'] = (int) $user['id'];

        return ['success' => true, 'message' => 'Login berhasil.'];
    }
}
