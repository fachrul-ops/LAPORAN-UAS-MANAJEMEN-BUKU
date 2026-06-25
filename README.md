# Aplikasi Manajemen Buku

Project UAS Dasar Pengembangan Aplikasi Web.

## Fitur

- Login dan register.
- Dashboard ringkasan jumlah buku.
- Tambah data buku.
- Lihat daftar buku.
- Ubah data buku.
- Hapus data buku.
- Nomor urut peminjam otomatis.
- Simpan genre buku.
- Simpan tanggal membaca.
- Validasi input sederhana.
- Database SQLite otomatis dibuat di folder `data`.
- Front-end dan back-end terhubung melalui API `api.php`.

## Teknologi

- HTML, CSS, JavaScript.
- PHP.
- SQLite.

## Cara Menjalankan

Pastikan PHP sudah terpasang, lalu jalankan:

```bash
php -S localhost:8000
```

Buka browser ke:

```text
http://localhost:8000
```

## Struktur MVC Sederhana

- `index.php`: View utama aplikasi.
- `assets/app.js`: Logika front-end dan pemanggilan API.
- `api.php`: Router API.
- `src/Auth.php`: Controller autentikasi.
- `src/BookController.php`: Controller data buku.
- `src/Database.php`: Koneksi database dan migrasi tabel.
- `data/database.sqlite`: File database yang dibuat otomatis.

## Endpoint API

- `POST api.php?action=register`
- `POST api.php?action=login`
- `POST api.php?action=logout`
- `GET api.php?action=session`
- `GET api.php?action=books`
- `POST api.php?action=books`
- `PUT api.php?action=books`
- `DELETE api.php?action=books`

## Saran Commit Git

Contoh minimal 5 commit:

```bash
git init
git add .
git commit -m "Initial project structure"
git checkout -b feature-auth
git add .
git commit -m "Add login and register feature"
git checkout -b feature-books
git add .
git commit -m "Add book CRUD API"
git checkout main
git merge feature-auth
git merge feature-books
git add .
git commit -m "Add dashboard interface"
git add .
git commit -m "Add project documentation"
```

## Pengujian Manual

- Register akun baru dengan username dan password valid.
- Login menggunakan akun yang dibuat.
- Tambah buku baru.
- Edit data buku.
- Hapus data buku.
- Coba input kosong atau tahun tidak valid untuk melihat validasi.
