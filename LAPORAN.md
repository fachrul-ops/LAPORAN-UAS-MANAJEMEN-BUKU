# Laporan Singkat UAS

## 1. Deskripsi Aplikasi

Aplikasi Manajemen Buku adalah aplikasi web sederhana untuk membantu pengguna mencatat koleksi buku. Pengguna dapat melakukan register, login, melihat dashboard, menambah buku, melihat daftar buku, mengubah buku, menghapus buku, mendapatkan nomor urut peminjam otomatis, mencatat genre, mencatat tanggal membaca, dan mencari buku berdasarkan judul, penulis, genre, atau nomor peminjam.

## 2. Desain Database

Database menggunakan SQLite dengan dua tabel utama.

### Tabel `users`

| Kolom | Tipe | Keterangan |
| --- | --- | --- |
| id | INTEGER | Primary key |
| username | TEXT | Username unik |
| password | TEXT | Password yang sudah di-hash |
| created_at | TEXT | Tanggal data dibuat |

### Tabel `books`

| Kolom | Tipe | Keterangan |
| --- | --- | --- |
| id | INTEGER | Primary key |
| user_id | INTEGER | Relasi ke tabel users |
| borrower_number | INTEGER | Nomor urut peminjam otomatis |
| title | TEXT | Judul buku |
| author | TEXT | Penulis buku |
| year | INTEGER | Tahun terbit |
| genre | TEXT | Genre buku |
| read_date | TEXT | Tanggal membaca |
| status | TEXT | Status baca |
| created_at | TEXT | Tanggal data dibuat |

## 3. Penjelasan MVC Sederhana

Project ini memakai pola MVC sederhana. Bagian View terdapat pada `index.php` dan `assets/styles.css` untuk tampilan. Bagian Controller terdapat pada `src/Auth.php` untuk login/register dan `src/BookController.php` untuk CRUD buku. Bagian Model atau akses data terdapat pada `src/Database.php`, yang menangani koneksi database dan pembuatan tabel.

File `api.php` berfungsi sebagai router API yang menerima request dari front-end JavaScript, lalu meneruskan proses ke controller yang sesuai.

## 4. Screenshot Aplikasi

Isi bagian ini dengan screenshot:

1. Halaman login/register.
2. Halaman dashboard.
3. Form tambah data.
4. Tampilan edit data.
5. Tampilan hapus data.

## 5. Screenshot GitHub Repository

Isi bagian ini dengan screenshot repository GitHub setelah project di-push.

## 6. Kesimpulan

Aplikasi Manajemen Buku berhasil memenuhi kebutuhan dasar project UAS, yaitu memiliki login/register, dashboard, fitur tambah data, lihat data, ubah data, hapus data, nomor urut peminjam otomatis, pencatatan genre dan tanggal membaca, validasi input sederhana, database, API, serta struktur kode yang dapat dijelaskan dengan pola MVC sederhana.
