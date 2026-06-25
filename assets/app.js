const authPanel = document.querySelector('#authPanel');
const dashboard = document.querySelector('#dashboard');
const authForm = document.querySelector('#authForm');
const authMessage = document.querySelector('#authMessage');
const authSubmit = document.querySelector('#authSubmit');
const tabs = document.querySelectorAll('.tab');
const logoutBtn = document.querySelector('#logoutBtn');
const bookForm = document.querySelector('#bookForm');
const bookMessage = document.querySelector('#bookMessage');
const bookRows = document.querySelector('#bookRows');
const searchInput = document.querySelector('#searchInput');
const cancelEditBtn = document.querySelector('#cancelEditBtn');
const formTitle = document.querySelector('#formTitle');
const totalBooks = document.querySelector('#totalBooks');
const readBooks = document.querySelector('#readBooks');
const unreadBooks = document.querySelector('#unreadBooks');

let mode = 'login';
let books = [];

const request = async (action, method = 'GET', body = null) => {
  const response = await fetch(`api.php?action=${action}`, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body ? JSON.stringify(body) : null,
  });

  return response.json();
};

const showDashboard = async () => {
  authPanel.classList.add('hidden');
  dashboard.classList.remove('hidden');
  await loadBooks();
};

const showAuth = () => {
  dashboard.classList.add('hidden');
  authPanel.classList.remove('hidden');
};

tabs.forEach((tab) => {
  tab.addEventListener('click', () => {
    mode = tab.dataset.mode;
    tabs.forEach((item) => item.classList.remove('active'));
    tab.classList.add('active');
    authSubmit.textContent = mode === 'login' ? 'Masuk' : 'Daftar';
    authMessage.textContent = '';
  });
});

authForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const payload = Object.fromEntries(new FormData(authForm));
  const result = await request(mode, 'POST', payload);
  authMessage.textContent = result.message;

  if (result.success) {
    authForm.reset();
    await showDashboard();
  }
});

logoutBtn.addEventListener('click', async () => {
  await request('logout', 'POST', {});
  resetForm();
  showAuth();
});

bookForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const payload = Object.fromEntries(new FormData(bookForm));
  payload.year = Number(payload.year);
  payload.read_date = payload.read_date || null;
  const action = payload.id ? 'PUT' : 'POST';
  const result = await request('books', action, payload);
  bookMessage.textContent = result.message;

  if (result.success) {
    resetForm();
    await loadBooks();
  }
});

cancelEditBtn.addEventListener('click', resetForm);
searchInput.addEventListener('input', renderBooks);

const loadBooks = async () => {
  const result = await request('books');
  if (!result.success) {
    showAuth();
    return;
  }

  books = result.data;
  totalBooks.textContent = result.summary.total;
  readBooks.textContent = result.summary.read;
  unreadBooks.textContent = result.summary.unread;
  renderBooks();
};

function renderBooks() {
  const keyword = searchInput.value.toLowerCase();
  const filtered = books.filter((book) =>
    book.title.toLowerCase().includes(keyword) ||
    book.author.toLowerCase().includes(keyword) ||
    (book.genre || '').toLowerCase().includes(keyword) ||
    String(book.borrower_number || '').includes(keyword)
  );

  if (filtered.length === 0) {
    bookRows.innerHTML = '<tr><td colspan="8" class="empty">Belum ada data buku.</td></tr>';
    return;
  }

  bookRows.innerHTML = filtered.map((book) => `
    <tr>
      <td>${book.borrower_number || '-'}</td>
      <td>${escapeHtml(book.title)}</td>
      <td>${escapeHtml(book.author)}</td>
      <td>${book.year}</td>
      <td>${escapeHtml(book.genre || '-')}</td>
      <td>${formatDate(book.read_date)}</td>
      <td><span class="badge">${book.status}</span></td>
      <td class="action-cell">
        <div class="row-actions">
          <button type="button" class="mini" onclick="editBook(${book.id})">Edit</button>
          <button type="button" class="mini danger" onclick="deleteBook(${book.id})">Hapus</button>
        </div>
      </td>
    </tr>
  `).join('');
}

window.editBook = (id) => {
  const book = books.find((item) => Number(item.id) === Number(id));
  if (!book) return;

  bookForm.id.value = book.id;
  bookForm.title.value = book.title;
  bookForm.author.value = book.author;
  bookForm.year.value = book.year;
  bookForm.genre.value = book.genre;
  bookForm.read_date.value = book.read_date || '';
  bookForm.status.value = book.status;
  formTitle.textContent = 'Ubah Buku';
  bookMessage.textContent = '';
};

window.deleteBook = async (id) => {
  const confirmed = confirm('Hapus data buku ini?');
  if (!confirmed) return;

  const result = await request('books', 'DELETE', { id });
  bookMessage.textContent = result.message;
  await loadBooks();
};

function resetForm() {
  bookForm.reset();
  bookForm.id.value = '';
  formTitle.textContent = 'Tambah Buku';
  bookMessage.textContent = '';
}

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, (char) => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#039;',
  }[char]));
}

function formatDate(value) {
  if (!value) return '-';

  const [year, month, day] = value.split('-');
  return `${day}/${month}/${year}`;
}

request('session').then((result) => {
  if (result.authenticated) {
    showDashboard();
  }
});
