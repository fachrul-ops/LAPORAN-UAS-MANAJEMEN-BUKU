<?php
session_start();
?>
<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Manajemen Buku</title>
  <link rel="icon" type="image/png" href="assets/logo-manajemen-buku.png">
  <link rel="stylesheet" href="assets/styles.css?v=20260621-logo">
</head>
<body>
  <main class="app-shell">
    <section class="auth-panel" id="authPanel">
      <div class="auth-intro">
        <img class="brand-logo brand-logo-large" src="assets/logo-manajemen-buku.png" alt="Logo Manajemen Buku">
        <p class="eyebrow">UAS Web</p>
        <h1>Manajemen Buku</h1>
        <p class="lead">Aplikasi sederhana untuk mencatat, mencari, mengubah, dan menghapus data buku perpustakaan pribadi.</p>
      </div>

      <form class="auth-card" id="authForm">
        <div class="tabs" role="tablist">
          <button class="tab active" type="button" data-mode="login">Login</button>
          <button class="tab" type="button" data-mode="register">Register</button>
        </div>
        <label>
          Username
          <input name="username" autocomplete="username" required minlength="3">
        </label>
        <label>
          Password
          <input name="password" type="password" autocomplete="current-password" required minlength="4">
        </label>
        <button class="primary" type="submit" id="authSubmit">Masuk</button>
        <p class="message" id="authMessage"></p>
      </form>
    </section>

    <section class="dashboard hidden" id="dashboard">
      <header class="topbar">
        <div class="dashboard-brand">
          <img class="brand-logo brand-logo-small" src="assets/logo-manajemen-buku.png" alt="Logo Manajemen Buku">
          <div>
            <p class="eyebrow">Dashboard</p>
            <h2>Data Buku</h2>
          </div>
        </div>
        <button class="ghost" type="button" id="logoutBtn">Keluar</button>
      </header>

      <section class="stats-grid" aria-label="Ringkasan data">
        <article>
          <span>Total Buku</span>
          <strong id="totalBooks">0</strong>
        </article>
        <article>
          <span>Sudah Dibaca</span>
          <strong id="readBooks">0</strong>
        </article>
        <article>
          <span>Belum Dibaca</span>
          <strong id="unreadBooks">0</strong>
        </article>
      </section>

      <section class="workspace">
        <form class="book-form" id="bookForm">
          <input type="hidden" name="id">
          <h3 id="formTitle">Tambah Buku</h3>
          <label>
            Judul Buku
            <input name="title" required maxlength="120">
          </label>
          <label>
            Penulis
            <input name="author" required maxlength="100">
          </label>
          <label>
            Tahun Terbit
            <input name="year" type="number" min="1900" max="2100" required>
          </label>
          <label>
            Genre Buku
            <input name="genre" required maxlength="80" placeholder="Contoh: Novel">
          </label>
          <label>
            Tanggal Membaca
            <input name="read_date" type="date">
          </label>
          <label>
            Status
            <select name="status" required>
              <option value="Belum Dibaca">Belum Dibaca</option>
              <option value="Sudah Dibaca">Sudah Dibaca</option>
            </select>
          </label>
          <div class="actions">
            <button class="primary" type="submit">Simpan</button>
            <button class="ghost" type="button" id="cancelEditBtn">Batal</button>
          </div>
          <p class="message" id="bookMessage"></p>
        </form>

        <section class="table-panel">
          <div class="table-tools">
            <h3>Daftar Buku</h3>
            <input id="searchInput" placeholder="Cari nomor, judul, penulis, atau genre">
          </div>
          <div class="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>No. Pinjam</th>
                  <th>Judul</th>
                  <th>Penulis</th>
                  <th>Tahun</th>
                  <th>Genre</th>
                  <th>Tanggal Membaca</th>
                  <th>Status</th>
                  <th>Aksi</th>
                </tr>
              </thead>
              <tbody id="bookRows"></tbody>
            </table>
          </div>
        </section>
      </section>
    </section>
  </main>

  <script src="assets/app.js?v=20260621-logo"></script>
</body>
</html>
