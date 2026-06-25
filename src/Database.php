<?php
declare(strict_types=1);

final class Database
{
    public static function connect(): PDO
    {
        $dataDir = __DIR__ . '/../data';
        if (!is_dir($dataDir)) {
            mkdir($dataDir, 0777, true);
        }

        $pdo = new PDO('sqlite:' . $dataDir . '/database.sqlite');
        $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
        $pdo->setAttribute(PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC);

        self::migrate($pdo);

        return $pdo;
    }

    private static function migrate(PDO $pdo): void
    {
        $pdo->exec(
            'CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )'
        );

        $pdo->exec(
            'CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                borrower_number INTEGER NOT NULL DEFAULT 1,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER NOT NULL,
                genre TEXT NOT NULL DEFAULT "Umum",
                read_date TEXT,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )'
        );

        self::addColumnIfMissing($pdo, 'books', 'borrower_number', 'INTEGER NOT NULL DEFAULT 1');
        self::addColumnIfMissing($pdo, 'books', 'genre', 'TEXT NOT NULL DEFAULT "Umum"');
        self::addColumnIfMissing($pdo, 'books', 'read_date', 'TEXT');
    }

    private static function addColumnIfMissing(PDO $pdo, string $table, string $column, string $definition): void
    {
        $columns = $pdo->query("PRAGMA table_info($table)")->fetchAll();
        $exists = array_filter($columns, fn ($item) => $item['name'] === $column);

        if (!$exists) {
            $pdo->exec("ALTER TABLE $table ADD COLUMN $column $definition");
        }
    }
}
