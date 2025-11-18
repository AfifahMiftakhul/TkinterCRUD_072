import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os

# Fungsi untuk membuat database dan tabel
def buat_database():
    conn = sqlite3.connect('nilai_siswa.db')
    cursor = conn.cursor()
    
    # Buat tabel jika belum ada
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_siswa TEXT NOT NULL,
            biologi REAL NOT NULL,
            fisika REAL NOT NULL,
            inggris REAL NOT NULL,
            prediksi_fakultas TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()

# Fungsi untuk menyimpan data ke database
def simpan_ke_database(nama, biologi, fisika, inggris, prediksi):
    try:
        conn = sqlite3.connect('nilai_siswa.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
            VALUES (?, ?, ?, ?, ?)
        ''', (nama, biologi, fisika, inggris, prediksi))
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

# Fungsi prediksi prodi berdasarkan aturan
def prediksi_prodi():
    try:
        # Ambil nilai dari entry
        nama = nama_entry.get().strip()
        biologi = float(biologi_entry.get())
        fisika = float(fisika_entry.get())
        inggris = float(inggris_entry.get())
        
        # Validasi input
        if not nama:
            messagebox.showerror("Error", "Nama siswa harus diisi!")
            return
            
        if biologi < 0 or biologi > 100 or fisika < 0 or fisika > 100 or inggris < 0 or inggris > 100:
            messagebox.showerror("Error", "Nilai harus antara 0-100!")
            return
        
        # Logika prediksi
        if biologi > fisika and biologi > inggris:
            prediksi = "Kedokteran"
        elif fisika > biologi and fisika > inggris:
            prediksi = "Teknik"
        elif inggris > biologi and inggris > fisika:
            prediksi = "Bahasa"
        else:
            # Jika ada nilai yang sama, prioritaskan berdasarkan urutan: Biologi > Fisika > Inggris
            if biologi == fisika and biologi > inggris:
                prediksi = "Kedokteran"  # Prioritas untuk Biologi
            elif biologi == inggris and biologi > fisika:
                prediksi = "Kedokteran"  # Prioritas untuk Biologi
            elif fisika == inggris and fisika > biologi:
                prediksi = "Teknik"  # Prioritas untuk Fisika
            else:
                prediksi = "Kedokteran"  # Default jika semua nilai sama
        
        # Tampilkan hasil prediksi
        hasil_label.config(text=f"Hasil Prediksi: {prediksi}")
        
        # Simpan ke database
        if simpan_ke_database(nama, biologi, fisika, inggris, prediksi):
            messagebox.showinfo("Sukses", f"Data {nama} berhasil disimpan!\nPrediksi: {prediksi}")
        else:
            messagebox.showerror("Error", "Gagal menyimpan data ke database!")
            
    except ValueError:
        messagebox.showerror("Error", "Nilai harus berupa angka!")
    except Exception as e:
        messagebox.showerror("Error", f"Terjadi kesalahan: {e}")

# Fungsi untuk melihat data dari database
def lihat_data():
    try:
        conn = sqlite3.connect('nilai_siswa.db')
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM nilai_siswa')
        data = cursor.fetchall()
        
        conn.close()
        
        # Tampilkan data di window baru
        tampilkan_data_window(data)
        
    except Exception as e:
        messagebox.showerror("Error", f"Gagal membaca data: {e}")

def tampilkan_data_window(data):
    data_window = tk.Toplevel(root)
    data_window.title("Data Nilai Siswa")
    data_window.geometry("600x400")
    
    # Frame untuk treeview
    frame = tk.Frame(data_window)
    frame.pack(fill="both", expand=True, padx=10, pady=10)
    
    # Treeview untuk menampilkan data
    tree = ttk.Treeview(frame, columns=("ID", "Nama", "Biologi", "Fisika", "Inggris", "Prediksi"), show="headings")
    
    # Set heading
    tree.heading("ID", text="ID")
    tree.heading("Nama", text="Nama Siswa")
    tree.heading("Biologi", text="Biologi")
    tree.heading("Fisika", text="Fisika")
    tree.heading("Inggris", text="Inggris")
    tree.heading("Prediksi", text="Prediksi Fakultas")
    
    # Set column width
    tree.column("ID", width=50)
    tree.column("Nama", width=150)
    tree.column("Biologi", width=80)
    tree.column("Fisika", width=80)
    tree.column("Inggris", width=80)
    tree.column("Prediksi", width=150)
    
    # Scrollbar
    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    
    # Pack treeview dan scrollbar
    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    
    # Insert data
    for row in data:
        tree.insert("", "end", values=row)

# Membuat window utama
root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("500x500")
root.resizable(True, True)

# Inisialisasi database
buat_database()

# Label judul aplikasi
judul_label = tk.Label(root, 
                      text="APLIKASI PREDIKSI PRODI PILIHAN", 
                      font=("Arial", 16, "bold"),
                      fg="blue")
judul_label.pack(pady=20)

# Frame untuk input data
input_frame = tk.Frame(root)
input_frame.pack(pady=20, padx=40, fill="both", expand=True)

# Input Nama Siswa
nama_frame = tk.Frame(input_frame)
nama_frame.pack(fill="x", pady=5)
nama_label = tk.Label(nama_frame, text="Nama Siswa:", width=15, anchor="w")
nama_label.pack(side="left", padx=(0, 10))
nama_entry = tk.Entry(nama_frame, width=20)
nama_entry.pack(side="left")

# Input Nilai Biologi
biologi_frame = tk.Frame(input_frame)
biologi_frame.pack(fill="x", pady=5)
biologi_label = tk.Label(biologi_frame, text="Nilai Biologi:", width=15, anchor="w")
biologi_label.pack(side="left", padx=(0, 10))
biologi_entry = tk.Entry(biologi_frame, width=10)
biologi_entry.pack(side="left")
biologi_satuan = tk.Label(biologi_frame, text="(0-100)")
biologi_satuan.pack(side="left", padx=(5, 0))

# Input Nilai Fisika
fisika_frame = tk.Frame(input_frame)
fisika_frame.pack(fill="x", pady=5)
fisika_label = tk.Label(fisika_frame, text="Nilai Fisika:", width=15, anchor="w")
fisika_label.pack(side="left", padx=(0, 10))
fisika_entry = tk.Entry(fisika_frame, width=10)
fisika_entry.pack(side="left")
fisika_satuan = tk.Label(fisika_frame, text="(0-100)")
fisika_satuan.pack(side="left", padx=(5, 0))

# Input Nilai Inggris
inggris_frame = tk.Frame(input_frame)
inggris_frame.pack(fill="x", pady=5)
inggris_label = tk.Label(inggris_frame, text="Nilai Inggris:", width=15, anchor="w")
inggris_label.pack(side="left", padx=(0, 10))
inggris_entry = tk.Entry(inggris_frame, width=10)
inggris_entry.pack(side="left")
inggris_satuan = tk.Label(inggris_frame, text="(0-100)")
inggris_satuan.pack(side="left", padx=(5, 0))

# Frame untuk button
button_frame = tk.Frame(root)
button_frame.pack(pady=20)

# Button untuk prediksi
prediksi_button = tk.Button(button_frame, 
                           text="Submit Nilai", 
                           command=prediksi_prodi,
                           font=("Arial", 12, "bold"),
                           bg="green",
                           fg="white",
                           padx=20,
                           pady=10)
prediksi_button.pack(side="left", padx=10)

# Button untuk melihat data
lihat_button = tk.Button(button_frame, 
                        text="Lihat Data", 
                        command=lihat_data,
                        font=("Arial", 12, "bold"),
                        bg="blue",
                        fg="white",
                        padx=20,
                        pady=10)
lihat_button.pack(side="left", padx=10)

# Label untuk menampilkan hasil prediksi
hasil_label = tk.Label(root, 
                      text="Hasil Prediksi: -", 
                      font=("Arial", 14, "bold"),
                      fg="red",
                      relief="solid",
                      padx=20,
                      pady=10)
hasil_label.pack(pady=20)

# Informasi tentang aplikasi
info_label = tk.Label(root, 
                     text="Keterangan:\n- Biologi tertinggi → Kedokteran\n- Fisika tertinggi → Teknik\n- Inggris tertinggi → Bahasa",
                     font=("Arial", 10),
                     fg="gray",
                     justify="left")
info_label.pack(pady=10)

# Menjalankan aplikasi
root.mainloop()