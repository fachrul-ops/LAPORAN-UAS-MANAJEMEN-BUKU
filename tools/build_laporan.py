from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Laporan_UAS_Manajemen_Buku.docx"
LOGO = ROOT / "assets" / "logo-manajemen-buku.png"

TEAL = "14746F"
TEAL_DARK = "0B4F4A"
ORANGE = "C97A31"
LIGHT_TEAL = "EAF5F3"
LIGHT_GRAY = "F2F4F7"
MID_GRAY = "667085"
WHITE = "FFFFFF"
BLACK = "1D2939"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=100, start=120, bottom=100, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_cell_width(cell, width_dxa):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_w = tc_pr.find(qn("w:tcW"))
    if tc_w is None:
        tc_w = OxmlElement("w:tcW")
        tc_pr.append(tc_w)
    tc_w.set(qn("w:w"), str(width_dxa))
    tc_w.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths):
    total = sum(widths)
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(total))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), "120")
    tbl_ind.set(qn("w:type"), "dxa")

    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths:
        grid_col = OxmlElement("w:gridCol")
        grid_col.set(qn("w:w"), str(width))
        grid.append(grid_col)

    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            set_cell_width(cell, widths[idx])
            set_cell_margins(cell)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_font(run, size=11, bold=False, color=BLACK, italic=False, name="Calibri"):
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), name)
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor.from_string(color)


def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run("Halaman ")
    set_font(run, size=9, color=MID_GRAY)
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = "PAGE"
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char1)
    run._r.append(instr_text)
    run._r.append(fld_char2)


def add_heading(doc, text, level=1):
    paragraph = doc.add_paragraph(style=f"Heading {level}")
    paragraph.add_run(text)
    return paragraph


def add_body(doc, text, bold_lead=None):
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if bold_lead and text.startswith(bold_lead):
        run = paragraph.add_run(bold_lead)
        set_font(run, bold=True)
        run = paragraph.add_run(text[len(bold_lead):])
        set_font(run)
    else:
        run = paragraph.add_run(text)
        set_font(run)
    return paragraph


def add_bullet(doc, text):
    paragraph = doc.add_paragraph(style="List Bullet")
    run = paragraph.add_run(text)
    set_font(run)
    return paragraph


def add_placeholder(doc, label, instruction="Tempel screenshot pada area ini"):
    table = doc.add_table(rows=1, cols=1)
    set_table_geometry(table, [9360])
    cell = table.cell(0, 0)
    set_cell_shading(cell, "F8FBFA")
    for _ in range(3):
        cell.add_paragraph()
    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(label)
    set_font(run, size=14, bold=True, color=TEAL)
    paragraph = cell.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(instruction)
    set_font(run, size=10, italic=True, color=MID_GRAY)
    for _ in range(3):
        cell.add_paragraph()
    caption = doc.add_paragraph()
    caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption.paragraph_format.space_after = Pt(10)
    run = caption.add_run(f"Gambar: {label}")
    set_font(run, size=9, italic=True, color=MID_GRAY)


doc = Document()
section = doc.sections[0]
section.page_width = Inches(8.5)
section.page_height = Inches(11)
section.top_margin = Inches(1)
section.bottom_margin = Inches(1)
section.left_margin = Inches(1)
section.right_margin = Inches(1)
section.header_distance = Inches(0.492)
section.footer_distance = Inches(0.492)
section.different_first_page_header_footer = True

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Calibri"
normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
normal.font.size = Pt(11)
normal.font.color.rgb = RGBColor.from_string(BLACK)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.15

heading_tokens = {
    "Heading 1": (16, TEAL_DARK, 16, 8),
    "Heading 2": (13, TEAL, 12, 6),
    "Heading 3": (12, TEAL_DARK, 8, 4),
}
for name, (size, color, before, after) in heading_tokens.items():
    style = styles[name]
    style.font.name = "Calibri"
    style._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    style._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    style.font.size = Pt(size)
    style.font.bold = True
    style.font.color.rgb = RGBColor.from_string(color)
    style.paragraph_format.space_before = Pt(before)
    style.paragraph_format.space_after = Pt(after)
    style.paragraph_format.keep_with_next = True

for list_style in ("List Bullet", "List Number"):
    style = styles[list_style]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    style.paragraph_format.left_indent = Inches(0.5)
    style.paragraph_format.first_line_indent = Inches(-0.25)
    style.paragraph_format.space_after = Pt(4)
    style.paragraph_format.line_spacing = 1.15

header = section.header
p = header.paragraphs[0]
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
run = p.add_run("LAPORAN UAS | MANAJEMEN BUKU")
set_font(run, size=9, bold=True, color=TEAL)
add_page_number(section.footer.paragraphs[0])

# Sampul
for _ in range(3):
    doc.add_paragraph()
if LOGO.exists():
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(LOGO), width=Inches(1.45))

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(18)
p.paragraph_format.space_after = Pt(8)
run = p.add_run("LAPORAN UJIAN AKHIR SEMESTER")
set_font(run, size=20, bold=True, color=TEAL_DARK)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(4)
run = p.add_run("APLIKASI MANAJEMEN BUKU")
set_font(run, size=26, bold=True, color=TEAL)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(34)
run = p.add_run("Mata Kuliah Dasar Pengembangan Aplikasi Web")
set_font(run, size=13, color=MID_GRAY)

identity = doc.add_table(rows=4, cols=2)
set_table_geometry(identity, [2400, 6960])
identity_data = [
    ("Nama", ": .............................................................."),
    ("NIM", ": .............................................................."),
    ("Kelas", ": .............................................................."),
    ("Dosen Pengampu", ": .............................................................."),
]
for row, values in zip(identity.rows, identity_data):
    for cell, value in zip(row.cells, values):
        cell.text = value
        set_cell_shading(cell, WHITE)
        for run in cell.paragraphs[0].runs:
            set_font(run, bold=(cell is row.cells[0]))

doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("TAHUN 2026")
set_font(run, size=12, bold=True, color=TEAL_DARK)

# Halaman 2 - ringkasan isi
doc.add_page_break()
add_heading(doc, "Daftar Isi Laporan", 1)
toc_items = [
    "1. Deskripsi Aplikasi",
    "2. Fitur dan Teknologi",
    "3. Desain Database",
    "4. Penjelasan Arsitektur MVC",
    "5. Screenshot Aplikasi",
    "6. Screenshot GitHub Repository",
    "7. Kesimpulan",
]
for item in toc_items:
    add_bullet(doc, item)

add_heading(doc, "Ringkasan Project", 1)
summary = doc.add_table(rows=5, cols=2)
set_table_geometry(summary, [2700, 6660])
summary_data = [
    ("Nama aplikasi", "Manajemen Buku"),
    ("Jenis aplikasi", "Aplikasi web CRUD dengan autentikasi"),
    ("Front-end", "HTML, CSS, dan JavaScript"),
    ("Back-end", "PHP dengan API berbasis JSON"),
    ("Database", "SQLite"),
]
for i, (label, value) in enumerate(summary_data):
    summary.cell(i, 0).text = label
    summary.cell(i, 1).text = value
    set_cell_shading(summary.cell(i, 0), LIGHT_TEAL)
    set_cell_shading(summary.cell(i, 1), WHITE)
    for run in summary.cell(i, 0).paragraphs[0].runs:
        set_font(run, bold=True, color=TEAL_DARK)
    for run in summary.cell(i, 1).paragraphs[0].runs:
        set_font(run)

add_heading(doc, "Tujuan Pembuatan", 1)
add_body(doc, "Project ini dibuat untuk menerapkan alur pengembangan aplikasi web mulai dari perancangan antarmuka, pembuatan API, pengelolaan database, implementasi autentikasi, pengujian fungsi CRUD, sampai dokumentasi dan publikasi source code melalui GitHub.")

# Halaman 3 - deskripsi
doc.add_page_break()
add_heading(doc, "1. Deskripsi Aplikasi", 1)
add_body(doc, "Aplikasi Manajemen Buku merupakan aplikasi web sederhana untuk mencatat dan mengelola koleksi buku. Setiap pengguna memiliki akun sendiri sehingga data buku tersimpan berdasarkan pengguna yang sedang login. Aplikasi menyediakan dashboard ringkasan dan fitur pengelolaan data yang mudah digunakan pada komputer maupun perangkat bergerak.")
add_body(doc, "Pengguna dapat mencatat judul buku, penulis, tahun terbit, genre, tanggal membaca, dan status baca. Nomor peminjam dibuat secara otomatis oleh sistem berdasarkan nomor terbesar milik pengguna ditambah satu. Seluruh data dikirim dari front-end ke back-end melalui API dan disimpan pada database SQLite.")

add_heading(doc, "2. Fitur Aplikasi", 1)
features = [
    "Register akun baru dan login menggunakan username serta password.",
    "Dashboard yang menampilkan total buku, buku sudah dibaca, dan buku belum dibaca.",
    "Tambah, lihat, ubah, dan hapus data buku.",
    "Nomor peminjam otomatis untuk setiap data baru.",
    "Pencarian berdasarkan nomor peminjam, judul, penulis, atau genre.",
    "Validasi input tahun, status, tanggal membaca, dan field wajib.",
    "Tampilan responsif dengan animasi ringan dan logo aplikasi.",
]
for item in features:
    add_bullet(doc, item)

add_heading(doc, "Teknologi yang Digunakan", 2)
add_body(doc, "HTML digunakan sebagai struktur halaman, CSS untuk desain responsif dan animasi, JavaScript untuk interaksi antarmuka serta pemanggilan API, PHP untuk autentikasi dan logika CRUD, sedangkan SQLite digunakan untuk penyimpanan data lokal berbentuk file.")

# Halaman 4 - database
doc.add_page_break()
add_heading(doc, "3. Desain Database", 1)
add_body(doc, "Database menggunakan SQLite dan disimpan pada file data/database.sqlite. Struktur database terdiri dari tabel users dan books. Relasi antara kedua tabel menggunakan kolom user_id pada tabel books yang mengacu pada id di tabel users.")

add_heading(doc, "Tabel users", 2)
users = doc.add_table(rows=1, cols=4)
headers = ["Kolom", "Tipe", "Aturan", "Keterangan"]
for cell, value in zip(users.rows[0].cells, headers):
    cell.text = value
users_data = [
    ("id", "INTEGER", "Primary Key", "Identitas unik pengguna"),
    ("username", "TEXT", "UNIQUE, NOT NULL", "Username untuk login"),
    ("password", "TEXT", "NOT NULL", "Password yang sudah di-hash"),
    ("created_at", "TEXT", "DEFAULT timestamp", "Waktu akun dibuat"),
]
for values in users_data:
    row = users.add_row()
    for cell, value in zip(row.cells, values):
        cell.text = value
set_table_geometry(users, [1700, 1500, 2400, 3760])
set_repeat_table_header(users.rows[0])

add_heading(doc, "Tabel books", 2)
books = doc.add_table(rows=1, cols=4)
for cell, value in zip(books.rows[0].cells, headers):
    cell.text = value
books_data = [
    ("id", "INTEGER", "Primary Key", "Identitas unik buku"),
    ("user_id", "INTEGER", "Foreign Key", "Pemilik data buku"),
    ("borrower_number", "INTEGER", "NOT NULL", "Nomor peminjam otomatis"),
    ("title", "TEXT", "NOT NULL", "Judul buku"),
    ("author", "TEXT", "NOT NULL", "Nama penulis"),
    ("year", "INTEGER", "NOT NULL", "Tahun terbit"),
    ("genre", "TEXT", "NOT NULL", "Genre buku"),
    ("read_date", "TEXT", "Opsional", "Tanggal membaca"),
    ("status", "TEXT", "NOT NULL", "Status sudah/belum dibaca"),
    ("created_at", "TEXT", "DEFAULT timestamp", "Waktu data dibuat"),
]
for values in books_data:
    row = books.add_row()
    for cell, value in zip(row.cells, values):
        cell.text = value
set_table_geometry(books, [1700, 1500, 2400, 3760])
set_repeat_table_header(books.rows[0])

for table in (users, books):
    for cell in table.rows[0].cells:
        set_cell_shading(cell, TEAL)
        for run in cell.paragraphs[0].runs:
            set_font(run, bold=True, color=WHITE)
    for row in table.rows[1:]:
        for cell in row.cells:
            for run in cell.paragraphs[0].runs:
                set_font(run, size=9.5)

# Halaman 5 - MVC
doc.add_page_break()
add_heading(doc, "4. Penjelasan Arsitektur MVC", 1)
add_body(doc, "Aplikasi menerapkan pola MVC sederhana. MVC memisahkan tampilan, logika pemrosesan, dan akses data agar kode lebih terstruktur, mudah diuji, serta mudah dikembangkan. Walaupun project tidak memakai framework, pembagian tanggung jawabnya mengikuti prinsip Model-View-Controller.")

mvc = doc.add_table(rows=1, cols=3)
for cell, value in zip(mvc.rows[0].cells, ["Komponen", "File", "Tanggung Jawab"]):
    cell.text = value
mvc_data = [
    ("Model", "src/Database.php", "Membuka koneksi SQLite, membuat tabel, dan menjalankan migrasi kolom."),
    ("View", "index.php, assets/styles.css", "Menampilkan halaman login, dashboard, form, tabel data, logo, dan desain responsif."),
    ("Controller", "src/Auth.php, src/BookController.php", "Memvalidasi input serta menangani login, register, tambah, baca, ubah, dan hapus data."),
    ("API Router", "api.php", "Menerima request HTTP/JSON dan meneruskannya ke controller yang sesuai."),
    ("Client Logic", "assets/app.js", "Mengelola interaksi pengguna, fetch API, pencarian, dan pembaruan tampilan."),
]
for values in mvc_data:
    row = mvc.add_row()
    for cell, value in zip(row.cells, values):
        cell.text = value
set_table_geometry(mvc, [1800, 2700, 4860])
set_repeat_table_header(mvc.rows[0])
for cell in mvc.rows[0].cells:
    set_cell_shading(cell, TEAL)
    for run in cell.paragraphs[0].runs:
        set_font(run, bold=True, color=WHITE)
for row in mvc.rows[1:]:
    for cell in row.cells:
        for run in cell.paragraphs[0].runs:
            set_font(run, size=9.5)

add_heading(doc, "Alur Kerja Aplikasi", 2)
steps = [
    "Pengguna mengisi form pada View.",
    "JavaScript mengirim request JSON ke api.php menggunakan Fetch API.",
    "api.php memeriksa session dan menentukan controller yang dijalankan.",
    "Controller memvalidasi input serta menjalankan query melalui koneksi database.",
    "API mengembalikan respons JSON dan JavaScript memperbarui tampilan.",
]
for item in steps:
    paragraph = doc.add_paragraph(style="List Number")
    run = paragraph.add_run(item)
    set_font(run)

# Halaman 6-7 screenshot aplikasi
doc.add_page_break()
add_heading(doc, "5. Screenshot Aplikasi", 1)
add_body(doc, "Bagian ini digunakan sebagai bukti bahwa fitur utama aplikasi telah berjalan. Ganti setiap kotak placeholder dengan screenshot terbaru dari browser.")
add_placeholder(doc, "Halaman Login dan Register")
add_placeholder(doc, "Dashboard dan Ringkasan Data")

doc.add_page_break()
add_heading(doc, "Screenshot Aplikasi (Lanjutan)", 1)
add_placeholder(doc, "Form Tambah Data Buku")
add_placeholder(doc, "Tabel Data dan Fitur Edit")
add_placeholder(doc, "Konfirmasi Hapus Data")

# Halaman 8 - GitHub dan kesimpulan
doc.add_page_break()
add_heading(doc, "6. Screenshot GitHub Repository", 1)
add_body(doc, "Tambahkan screenshot halaman utama repository GitHub yang memperlihatkan nama repository, daftar file project, branch, dan riwayat commit.")
add_placeholder(doc, "Repository GitHub", "Tempel screenshot repository dan riwayat commit pada area ini")

add_heading(doc, "7. Kesimpulan", 1)
add_body(doc, "Aplikasi Manajemen Buku berhasil memenuhi kebutuhan dasar project UAS Dasar Pengembangan Aplikasi Web. Aplikasi memiliki autentikasi pengguna, dashboard, operasi CRUD, validasi input, nomor peminjam otomatis, pencarian data, database SQLite, serta komunikasi front-end dan back-end melalui API.")
add_body(doc, "Penerapan pola MVC sederhana membantu memisahkan tampilan, logika aplikasi, dan akses database. Penggunaan Git selama pengembangan juga mendukung pencatatan perubahan, pembuatan branch, proses merge, dan publikasi source code ke GitHub. Dengan demikian, project ini menunjukkan alur pengembangan aplikasi web dari perancangan, implementasi, pengujian, dokumentasi, sampai publikasi repository.")

# Apply consistent table formatting after all content is present.
for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_after = Pt(2)
                paragraph.paragraph_format.line_spacing = 1.05

doc.core_properties.title = "Laporan UAS Aplikasi Manajemen Buku"
doc.core_properties.subject = "Dasar Pengembangan Aplikasi Web"
doc.core_properties.author = "Mahasiswa"
doc.core_properties.keywords = "UAS, Manajemen Buku, PHP, SQLite, MVC"

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUTPUT)
print(OUTPUT)
