<?php
declare(strict_types=1);

final class BookController
{
    private const STATUSES = ['Belum Dibaca', 'Sudah Dibaca'];

    public function __construct(private PDO $db)
    {
    }

    public function index(int $userId): array
    {
        $statement = $this->db->prepare('SELECT * FROM books WHERE user_id = :user_id ORDER BY id DESC');
        $statement->execute([':user_id' => $userId]);
        $items = $statement->fetchAll();

        return [
            'success' => true,
            'data' => $items,
            'summary' => [
                'total' => count($items),
                'read' => count(array_filter($items, fn ($book) => $book['status'] === 'Sudah Dibaca')),
                'unread' => count(array_filter($items, fn ($book) => $book['status'] === 'Belum Dibaca')),
            ],
        ];
    }

    public function store(int $userId, array $input): array
    {
        $data = $this->validate($input);
        if (!$data['valid']) {
            return ['success' => false, 'message' => $data['message']];
        }

        $borrowerNumber = $this->nextBorrowerNumber($userId);

        $statement = $this->db->prepare(
            'INSERT INTO books (user_id, borrower_number, title, author, year, genre, read_date, status)
             VALUES (:user_id, :borrower_number, :title, :author, :year, :genre, :read_date, :status)'
        );
        $statement->execute([
            ':user_id' => $userId,
            ':borrower_number' => $borrowerNumber,
            ':title' => $data['title'],
            ':author' => $data['author'],
            ':year' => $data['year'],
            ':genre' => $data['genre'],
            ':read_date' => $data['read_date'],
            ':status' => $data['status'],
        ]);

        return ['success' => true, 'message' => 'Data buku berhasil ditambahkan.'];
    }

    public function update(int $userId, array $input): array
    {
        $id = (int) ($input['id'] ?? 0);
        $data = $this->validate($input);

        if ($id < 1 || !$data['valid']) {
            return ['success' => false, 'message' => $data['message'] ?? 'Data tidak valid.'];
        }

        $statement = $this->db->prepare(
            'UPDATE books
             SET title = :title, author = :author, year = :year, genre = :genre, read_date = :read_date, status = :status
             WHERE id = :id AND user_id = :user_id'
        );
        $statement->execute([
            ':id' => $id,
            ':user_id' => $userId,
            ':title' => $data['title'],
            ':author' => $data['author'],
            ':year' => $data['year'],
            ':genre' => $data['genre'],
            ':read_date' => $data['read_date'],
            ':status' => $data['status'],
        ]);

        return ['success' => true, 'message' => 'Data buku berhasil diperbarui.'];
    }

    public function destroy(int $userId, array $input): array
    {
        $id = (int) ($input['id'] ?? 0);
        if ($id < 1) {
            return ['success' => false, 'message' => 'ID buku tidak valid.'];
        }

        $statement = $this->db->prepare('DELETE FROM books WHERE id = :id AND user_id = :user_id');
        $statement->execute([':id' => $id, ':user_id' => $userId]);

        return ['success' => true, 'message' => 'Data buku berhasil dihapus.'];
    }

    private function validate(array $input): array
    {
        $title = trim((string) ($input['title'] ?? ''));
        $author = trim((string) ($input['author'] ?? ''));
        $year = (int) ($input['year'] ?? 0);
        $genre = trim((string) ($input['genre'] ?? ''));
        $readDate = trim((string) ($input['read_date'] ?? ''));
        $status = (string) ($input['status'] ?? '');

        if ($title === '' || $author === '' || $genre === '') {
            return ['valid' => false, 'message' => 'Judul, penulis, dan genre wajib diisi.'];
        }

        if ($year < 1900 || $year > 2100) {
            return ['valid' => false, 'message' => 'Tahun terbit harus di antara 1900 sampai 2100.'];
        }

        if ($readDate !== '' && !preg_match('/^\d{4}-\d{2}-\d{2}$/', $readDate)) {
            return ['valid' => false, 'message' => 'Format tanggal membaca tidak valid.'];
        }

        if (!in_array($status, self::STATUSES, true)) {
            return ['valid' => false, 'message' => 'Status buku tidak valid.'];
        }

        return [
            'valid' => true,
            'title' => $title,
            'author' => $author,
            'year' => $year,
            'genre' => $genre,
            'read_date' => $readDate !== '' ? $readDate : null,
            'status' => $status,
        ];
    }

    private function nextBorrowerNumber(int $userId): int
    {
        $statement = $this->db->prepare('SELECT COALESCE(MAX(borrower_number), 0) + 1 FROM books WHERE user_id = :user_id');
        $statement->execute([':user_id' => $userId]);

        return (int) $statement->fetchColumn();
    }
}
