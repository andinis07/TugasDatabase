 # =========================================================
# IMPORT LIBRARY
# =========================================================

import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

# =========================================================
# ROOT WINDOW
# =========================================================

root = tk.Tk()
root.title("Aplikasi KRS dan KHS Mahasiswa")
root.geometry("1400x750")
root.config(bg="#E5E5E5")

# =========================================================
# DATA STORAGE
# =========================================================

data_mahasiswa = []
data_dosen = []
data_matakuliah = []
data_krs = []
data_nilai = []

# =========================================================
# KONEKSI DATABASE MYSQL
# =========================================================

def koneksi_database():

    try:

        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="db_akademik"
        )

        return conn

    except:
        return None

# =========================================================
# KONVERSI NILAI
# =========================================================

def konversi_nilai(nilai_angka):

    try:

        nilai_angka = float(nilai_angka)

        if nilai_angka >= 85:
            return "A", 4

        elif nilai_angka >= 75:
            return "B", 3

        elif nilai_angka >= 65:
            return "C", 2

        elif nilai_angka >= 50:
            return "D", 1

        else:
            return "E", 0

    except:
        return "E", 0

# =========================================================
# DATA AWAL
# =========================================================

data_mahasiswa.extend([

    [
        "2411422001",
        "ANDINI",
        "INFORMATIKA",
        "Perempuan",
        "PALU",
        "12-07-2006",
        "Jl. Padat Karya",
        "Lolu",
        "Lolu Selatan",
        "Palu Timur",
        "Palu",
        "Sulawesi Tengah"
    ],

    [
        "2411422002",
        "MUTMAINAH",
        "INFORMATIKA",
        "Perempuan",
        "PALU",
        "14-07-2006",
        "Jl. Kompas",
        "Tondo",
        "Tondo",
        "Mantikulore",
        "Palu",
        "Sulawesi Tengah"
    ],

    [
        "2411422003",
        "ALE",
        "INFORMATIKA",
        "Laki-Laki",
        "PALU",
        "13-07-2006",
        "Jl. Tondo",
        "Besusu",
        "Besusu Barat",
        "Palu Timur",
        "Palu",
        "Sulawesi Tengah"
    ],

    [
        "2411422004",
        "RISKI",
        "SISTEM INFORMASI",
        "Laki-Laki",
        "SIGI",
        "11-03-2005",
        "Jl. Siranindi",
        "Silae",
        "Silae",
        "Ulujadi",
        "Palu",
        "Sulawesi Tengah"
    ],

    [
        "2411422005",
        "NISA",
        "TEKNIK KOMPUTER",
        "Perempuan",
        "DONGGALA",
        "02-01-2006",
        "Jl. Gawalise",
        "Balaroa",
        "Balaroa",
        "Palu Barat",
        "Palu",
        "Sulawesi Tengah"
    ]

])

data_dosen.extend([

    ["D001", "Dr. Ahmad", "Laki-Laki", "Informatika"],
    ["D002", "Siti Aminah", "Perempuan", "Sistem Informasi"],
    ["D003", "Rizky", "Laki-Laki", "Teknik Komputer"],
    ["D004", "Rahmawati", "Perempuan", "Informatika"],
    ["D005", "Yusuf", "Laki-Laki", "Sistem Informasi"]

])

data_matakuliah.extend([

    ["IF101", "Algoritma", "3", "1"],
    ["IF102", "Basis Data", "3", "2"],
    ["IF103", "Pemrograman Python", "4", "2"],
    ["IF104", "Jaringan Komputer", "3", "3"],
    ["IF105", "Kecerdasan Buatan", "3", "4"]

])

data_krs.extend([

    ["KRS001", "2411422001", "ANDINI", "IF101", "Algoritma"],
    ["KRS002", "2411422001", "ANDINI", "IF102", "Basis Data"],
    ["KRS003", "2411422002", "MUTMAINAH", "IF103", "Pemrograman Python"],
    ["KRS004", "2411422003", "ALE", "IF104", "Jaringan Komputer"],
    ["KRS005", "2411422003", "ALE", "IF105", "Kecerdasan Buatan"]

])

data_nilai.extend([

    ["2411422001", "ANDINI", "IF101", "Algoritma", "3", "90", "A", "4"],
    ["2411422001", "ANDINI", "IF102", "Basis Data", "3", "80", "B", "3"],
    ["2411422002", "MUTMAINAH", "IF103", "Pemrograman Python", "4", "85", "A", "4"],
    ["2411422003", "ALE", "IF104", "Jaringan Komputer", "3", "75", "B", "3"],
    ["2411422003", "ALE", "IF105", "Kecerdasan Buatan", "3", "88", "A", "4"]

])

# =========================================================
# CLEAR CONTENT
# =========================================================

def clear_content():

    for widget in content.winfo_children():
        widget.destroy()

# =========================================================
# HEADER
# =========================================================

judul = tk.Label(
    root,
    text="SISTEM INFORMASI KRS DAN KHS MAHASISWA",
    font=("Arial", 22, "bold"),
    bg="#E5E5E5",
    fg="black"
)

judul.pack(pady=15)

# =========================================================
# MAIN FRAME
# =========================================================

main_frame = tk.Frame(root, bg="#E5E5E5")
main_frame.pack(fill=tk.BOTH, expand=True)

# =========================================================
# SIDEBAR
# =========================================================

sidebar = tk.Frame(main_frame, bg="#DCDCDC", width=250)
sidebar.pack(side=tk.LEFT, fill=tk.Y)
sidebar.pack_propagate(False)

content = tk.Frame(main_frame, bg="#F2F2F2")
content.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

# =========================================================
# MENU UTAMA
# =========================================================

def menu_utama():

    clear_content()

    frame = tk.Frame(content, bg="#F2F2F2")
    frame.pack(expand=True)

    tk.Label(
        frame,
        text="MENU UTAMA SISTEM AKADEMIK",
        font=("Arial", 24, "bold"),
        bg="#F2F2F2"
    ).pack(pady=30)

    tk.Label(
        frame,
        text="Aplikasi Pengolahan Data Mahasiswa, Dosen, Mata Kuliah, KRS, KHS dan Nilai",
        font=("Arial", 14),
        bg="#F2F2F2"
    ).pack(pady=10)

# =========================================================
# FORM MAHASISWA
# =========================================================

def form_mahasiswa():

    clear_content()

    tk.Label(
        content,
        text="FORM DATA MAHASISWA",
        font=("Arial", 18, "bold"),
        bg="#F2F2F2"
    ).pack(pady=10)

    frame = tk.Frame(content, bg="#F2F2F2")
    frame.pack()

    fields = [

        "NIM",
        "Nama Mahasiswa",
        "Program Studi",
        "Jenis Kelamin",
        "Tempat Lahir",
        "Tanggal Lahir",
        "Alamat",
        "Desa",
        "Kelurahan",
        "Kecamatan",
        "Kabupaten",
        "Provinsi"

    ]

    entries = {}

    for i, field in enumerate(fields):

        tk.Label(
            frame,
            text=field,
            font=("Arial", 11),
            bg="#F2F2F2"
        ).grid(row=i, column=0, padx=10, pady=5, sticky="w")

        if field == "Jenis Kelamin":

            ent = ttk.Combobox(
                frame,
                values=["Laki-Laki", "Perempuan"],
                width=37,
                state="readonly"
            )

        else:

            ent = tk.Entry(frame, width=40)

        ent.grid(row=i, column=1, padx=10, pady=5)

        entries[field] = ent

    tree = ttk.Treeview(
        content,
        columns=fields,
        show="headings",
        height=8
    )

    for col in fields:

        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="center")

    tree.pack(pady=15, fill="x")

    def tampil_data():

        tree.delete(*tree.get_children())

        for row in data_mahasiswa:
            tree.insert("", tk.END, values=row)

    def bersihkan():

        for field in fields:

            if field == "Jenis Kelamin":
                entries[field].set("")
            else:
                entries[field].delete(0, tk.END)

    def simpan():

        data = [entries[f].get() for f in fields]

        data_mahasiswa.append(data)

        tampil_data()

        bersihkan()

    def ubah():

        pilih = tree.selection()

        if pilih:

            index = tree.index(pilih[0])

            data_mahasiswa[index] = [entries[f].get() for f in fields]

            tampil_data()

    def hapus():

        pilih = tree.selection()

        if pilih:

            item = tree.item(pilih[0])["values"]

            data_mahasiswa.remove(item)

            tampil_data()

    def pilih_data(event):

        pilih = tree.selection()

        if pilih:

            values = tree.item(pilih[0])["values"]

            for i, field in enumerate(fields):

                if field == "Jenis Kelamin":
                    entries[field].set(values[i])

                else:
                    entries[field].delete(0, tk.END)
                    entries[field].insert(0, values[i])

    tree.bind("<<TreeviewSelect>>", pilih_data)

    tombol = tk.Frame(content, bg="#F2F2F2")
    tombol.pack(pady=10)

    tombol_data = [

        ("SIMPAN", "green", simpan),
        ("UBAH", "orange", ubah),
        ("HAPUS", "red", hapus),
        ("BERSIHKAN", "gray", bersihkan),
        ("TAMPIL DATA", "blue", tampil_data)

    ]

    for i, (txt, warna, cmd) in enumerate(tombol_data):

        tk.Button(
            tombol,
            text=txt,
            width=14,
            bg=warna,
            fg="white",
            command=cmd
        ).grid(row=0, column=i, padx=5)

    tampil_data()

# =========================================================
# FORM DOSEN
# =========================================================

def form_dosen():

    clear_content()

    tk.Label(
        content,
        text="FORM DATA DOSEN",
        font=("Arial", 18, "bold"),
        bg="#F2F2F2"
    ).pack(pady=10)

    frame = tk.Frame(content, bg="#F2F2F2")
    frame.pack()

    fields = [
        "NIDN",
        "Nama Dosen",
        "Jenis Kelamin",
        "Program Studi"
    ]

    entries = {}

    for i, field in enumerate(fields):

        tk.Label(
            frame,
            text=field,
            bg="#F2F2F2"
        ).grid(row=i, column=0, padx=10, pady=5)

        if field == "Jenis Kelamin":

            ent = ttk.Combobox(
                frame,
                values=["Laki-Laki", "Perempuan"],
                width=37,
                state="readonly"
            )

        else:

            ent = tk.Entry(frame, width=40)

        ent.grid(row=i, column=1, padx=10, pady=5)

        entries[field] = ent

    tree = ttk.Treeview(
        content,
        columns=fields,
        show="headings",
        height=8
    )

    for col in fields:

        tree.heading(col, text=col)
        tree.column(col, width=220, anchor="center")

    tree.pack(pady=20)

    def tampil():

        tree.delete(*tree.get_children())

        for row in data_dosen:
            tree.insert("", tk.END, values=row)

    def bersihkan():

        for field in fields:

            if field == "Jenis Kelamin":
                entries[field].set("")
            else:
                entries[field].delete(0, tk.END)

    def simpan():

        data_dosen.append([entries[f].get() for f in fields])

        tampil()

        bersihkan()

    def ubah():

        pilih = tree.selection()

        if pilih:

            index = tree.index(pilih[0])

            data_dosen[index] = [entries[f].get() for f in fields]

            tampil()

    def hapus():

        pilih = tree.selection()

        if pilih:

            item = tree.item(pilih[0])["values"]

            data_dosen.remove(item)

            tampil()

    def pilih_data(event):

        pilih = tree.selection()

        if pilih:

            values = tree.item(pilih[0])["values"]

            for i, field in enumerate(fields):

                if field == "Jenis Kelamin":
                    entries[field].set(values[i])

                else:
                    entries[field].delete(0, tk.END)
                    entries[field].insert(0, values[i])

    tree.bind("<<TreeviewSelect>>", pilih_data)

    tombol = tk.Frame(content, bg="#F2F2F2")
    tombol.pack()

    tombol_data = [

        ("SIMPAN", "green", simpan),
        ("UBAH", "orange", ubah),
        ("HAPUS", "red", hapus),
        ("BERSIHKAN", "gray", bersihkan),
        ("TAMPIL DATA", "blue", tampil)

    ]

    for i, (txt, warna, cmd) in enumerate(tombol_data):

        tk.Button(
            tombol,
            text=txt,
            width=14,
            bg=warna,
            fg="white",
            command=cmd
        ).grid(row=0, column=i, padx=5)

    tampil()

# =========================================================
# FORM MATA KULIAH
# =========================================================

def form_matakuliah():

    clear_content()

    tk.Label(
        content,
        text="FORM DATA MATA KULIAH",
        font=("Arial", 18, "bold"),
        bg="#F2F2F2"
    ).pack(pady=10)

    frame = tk.Frame(content, bg="#F2F2F2")
    frame.pack()

    fields = [
        "Kode MK",
        "Nama Mata Kuliah",
        "SKS",
        "Semester"
    ]

    entries = {}

    for i, field in enumerate(fields):

        tk.Label(
            frame,
            text=field,
            bg="#F2F2F2"
        ).grid(row=i, column=0, padx=10, pady=5)

        ent = tk.Entry(frame, width=40)

        ent.grid(row=i, column=1, padx=10, pady=5)

        entries[field] = ent

    tree = ttk.Treeview(
        content,
        columns=fields,
        show="headings",
        height=8
    )

    for col in fields:

        tree.heading(col, text=col)
        tree.column(col, width=220, anchor="center")

    tree.pack(pady=20)

    def tampil():

        tree.delete(*tree.get_children())

        for row in data_matakuliah:
            tree.insert("", tk.END, values=row)

    def bersihkan():

        for field in fields:
            entries[field].delete(0, tk.END)

    def simpan():

        data_matakuliah.append([entries[f].get() for f in fields])

        tampil()

        bersihkan()

    def ubah():

        pilih = tree.selection()

        if pilih:

            index = tree.index(pilih[0])

            data_matakuliah[index] = [entries[f].get() for f in fields]

            tampil()

    def hapus():

        pilih = tree.selection()

        if pilih:

            item = tree.item(pilih[0])["values"]

            data_matakuliah.remove(item)

            tampil()

    def pilih_data(event):

        pilih = tree.selection()

        if pilih:

            values = tree.item(pilih[0])["values"]

            for i, field in enumerate(fields):

                entries[field].delete(0, tk.END)
                entries[field].insert(0, values[i])

    tree.bind("<<TreeviewSelect>>", pilih_data)

    tombol = tk.Frame(content, bg="#F2F2F2")
    tombol.pack()

    tombol_data = [

        ("SIMPAN", "green", simpan),
        ("UBAH", "orange", ubah),
        ("HAPUS", "red", hapus),
        ("BERSIHKAN", "gray", bersihkan),
        ("TAMPIL DATA", "blue", tampil)

    ]

    for i, (txt, warna, cmd) in enumerate(tombol_data):

        tk.Button(
            tombol,
            text=txt,
            width=14,
            bg=warna,
            fg="white",
            command=cmd
        ).grid(row=0, column=i, padx=5)

    tampil()

# =========================================================
# FORM KRS
# =========================================================

def form_krs():

    clear_content()

    tk.Label(
        content,
        text="FORM DATA KRS",
        font=("Arial", 18, "bold"),
        bg="#F2F2F2"
    ).pack(pady=10)

    frame = tk.Frame(content, bg="#F2F2F2")
    frame.pack()

    fields = [
        "ID KRS",
        "NIM",
        "Nama Mahasiswa",
        "Kode MK",
        "Nama Mata Kuliah"
    ]

    entries = {}

    for i, field in enumerate(fields):

        tk.Label(
            frame,
            text=field,
            bg="#F2F2F2"
        ).grid(row=i, column=0, padx=10, pady=5)

        ent = tk.Entry(frame, width=40)

        ent.grid(row=i, column=1, padx=10, pady=5)

        entries[field] = ent

    tree = ttk.Treeview(
        content,
        columns=fields,
        show="headings",
        height=8
    )

    for col in fields:

        tree.heading(col, text=col)
        tree.column(col, width=220, anchor="center")

    tree.pack(pady=20)

    def tampil():

        tree.delete(*tree.get_children())

        for row in data_krs:
            tree.insert("", tk.END, values=row)

    def bersihkan():

        for field in fields:
            entries[field].delete(0, tk.END)

    def simpan():

        data_krs.append([entries[f].get() for f in fields])

        tampil()

        bersihkan()

    def ubah():

        pilih = tree.selection()

        if pilih:

            index = tree.index(pilih[0])

            data_krs[index] = [entries[f].get() for f in fields]

            tampil()

    def hapus():

        pilih = tree.selection()

        if pilih:

            item = tree.item(pilih[0])["values"]

            data_krs.remove(item)

            tampil()

    def pilih_data(event):

        pilih = tree.selection()

        if pilih:

            values = tree.item(pilih[0])["values"]

            for i, field in enumerate(fields):

                entries[field].delete(0, tk.END)
                entries[field].insert(0, values[i])

    tree.bind("<<TreeviewSelect>>", pilih_data)

    tombol = tk.Frame(content, bg="#F2F2F2")
    tombol.pack()

    tombol_data = [

        ("SIMPAN", "green", simpan),
        ("UBAH", "orange", ubah),
        ("HAPUS", "red", hapus),
        ("BERSIHKAN", "gray", bersihkan),
        ("TAMPIL DATA", "blue", tampil)

    ]

    for i, (txt, warna, cmd) in enumerate(tombol_data):

        tk.Button(
            tombol,
            text=txt,
            width=14,
            bg=warna,
            fg="white",
            command=cmd
        ).grid(row=0, column=i, padx=5)

    tampil()

# =========================================================
# FORM NILAI
# =========================================================

def form_nilai():

    clear_content()

    tk.Label(
        content,
        text="FORM INPUT NILAI MAHASISWA",
        font=("Arial", 18, "bold"),
        bg="#F2F2F2"
    ).pack(pady=10)

    frame = tk.Frame(content, bg="#F2F2F2")
    frame.pack()

    fields = [

        "NIM",
        "Nama Mahasiswa",
        "Kode MK",
        "Nama Mata Kuliah",
        "SKS",
        "Nilai Angka",
        "Nilai Huruf",
        "Bobot"

    ]

    entries = {}

    for i, field in enumerate(fields):

        tk.Label(
            frame,
            text=field,
            bg="#F2F2F2"
        ).grid(row=i, column=0, padx=10, pady=5)

        ent = tk.Entry(frame, width=40)

        ent.grid(row=i, column=1, padx=10, pady=5)

        entries[field] = ent

    tree = ttk.Treeview(
        content,
        columns=fields,
        show="headings",
        height=8
    )

    for col in fields:

        tree.heading(col, text=col)
        tree.column(col, width=140, anchor="center")

    tree.pack(pady=20)

    def tampil():

        tree.delete(*tree.get_children())

        for row in data_nilai:
            tree.insert("", tk.END, values=row)

    def bersihkan():

        for field in fields:
            entries[field].delete(0, tk.END)

    def hitung():

        huruf, bobot = konversi_nilai(entries["Nilai Angka"].get())

        entries["Nilai Huruf"].delete(0, tk.END)
        entries["Nilai Huruf"].insert(0, huruf)

        entries["Bobot"].delete(0, tk.END)
        entries["Bobot"].insert(0, bobot)

    def simpan():

        data_nilai.append([entries[f].get() for f in fields])

        tampil()

        bersihkan()

    tombol = tk.Frame(content, bg="#F2F2F2")
    tombol.pack()

    tombol_data = [

        ("HITUNG NILAI", "blue", hitung),
        ("SIMPAN", "green", simpan),
        ("BERSIHKAN", "gray", bersihkan),
        ("TAMPIL DATA", "orange", tampil)

    ]

    for i, (txt, warna, cmd) in enumerate(tombol_data):

        tk.Button(
            tombol,
            text=txt,
            width=15,
            bg=warna,
            fg="white",
            command=cmd
        ).grid(row=0, column=i, padx=5)

    tampil()

# =========================================================
# LAPORAN KRS
# =========================================================

def laporan_krs():

    clear_content()

    tk.Label(
        content,
        text="LAPORAN KRS MAHASISWA",
        font=("Arial", 18, "bold"),
        bg="#F2F2F2"
    ).pack(pady=10)

    tree = ttk.Treeview(
        content,
        columns=("ID", "NIM", "Nama", "Kode", "MK"),
        show="headings",
        height=12
    )

    kolom = ["ID", "NIM", "Nama", "Kode", "MK"]

    for col in kolom:

        tree.heading(col, text=col)
        tree.column(col, width=220)

    tree.pack(pady=20)

    for row in data_krs:
        tree.insert("", tk.END, values=row)

# =========================================================
# LAPORAN KHS
# =========================================================

def laporan_khs():

    clear_content()

    tk.Label(
        content,
        text="LAPORAN KHS MAHASISWA",
        font=("Arial", 18, "bold"),
        bg="#F2F2F2"
    ).pack(pady=10)

    frame = tk.Frame(content, bg="#F2F2F2")
    frame.pack()

    tk.Label(
        frame,
        text="Masukkan NIM",
        bg="#F2F2F2"
    ).grid(row=0, column=0)

    entry_nim = tk.Entry(frame, width=30)
    entry_nim.grid(row=0, column=1)

    hasil = tk.Label(
        content,
        text="",
        font=("Arial", 12, "bold"),
        bg="#F2F2F2"
    )

    hasil.pack(pady=20)

    def tampilkan():

        nim = entry_nim.get()

        total_sks = 0
        total_mutu = 0

        for row in data_nilai:

            if row[0] == nim:

                sks = int(row[4])
                bobot = int(row[7])

                total_sks += sks
                total_mutu += (sks * bobot)

        if total_sks > 0:
            ip = total_mutu / total_sks
        else:
            ip = 0

        hasil.config(
            text=f"TOTAL SKS = {total_sks} | TOTAL MUTU = {total_mutu} | IP = {ip:.2f}"
        )

    tk.Button(
        frame,
        text="TAMPILKAN",
        bg="green",
        fg="white",
        command=tampilkan
    ).grid(row=0, column=2, padx=10)

# =========================================================
# EXPORT PDF
# =========================================================

def export_pdf():

    pdf = canvas.Canvas(
        "laporan_khs.pdf",
        pagesize=letter
    )

    pdf.drawString(
        200,
        750,
        "LAPORAN NILAI MAHASISWA"
    )

    y = 700

    for row in data_nilai:

        text = f"{row[0]} | {row[1]} | {row[3]} | {row[5]}"

        pdf.drawString(50, y, text)

        y -= 20

    pdf.save()

    messagebox.showinfo(
        "Sukses",
        "PDF berhasil dibuat"
    )

# =========================================================
# SIDEBAR
# =========================================================

tk.Label(
    sidebar,
    text="NAVIGASI MENU",
    font=("Arial", 14, "bold"),
    bg="#DCDCDC"
).pack(pady=20)

menu_sidebar = [

    ("Menu Utama", menu_utama),
    ("Form Mahasiswa", form_mahasiswa),
    ("Form Dosen", form_dosen),
    ("Form Mata Kuliah", form_matakuliah),
    ("Form Input KRS", form_krs),
    ("Form Nilai", form_nilai),
    ("Laporan KRS", laporan_krs),
    ("Laporan KHS", laporan_khs)

]

for text, cmd in menu_sidebar:

    tk.Button(
        sidebar,
        text=text,
        width=22,
        height=2,
        command=cmd
    ).pack(pady=5)

tk.Button(
    sidebar,
    text="EXPORT PDF",
    width=22,
    height=2,
    bg="purple",
    fg="white",
    command=export_pdf
).pack(pady=5)

tk.Button(
    sidebar,
    text="KELUAR",
    width=22,
    height=2,
    bg="#F4C2C2",
    command=root.destroy
).pack(pady=30)

# =========================================================
# FIRST PAGE
# =========================================================

menu_utama()

# =========================================================
# RUN APP
# =========================================================

root.mainloop()