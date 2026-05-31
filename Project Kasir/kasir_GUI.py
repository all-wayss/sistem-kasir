import customtkinter as ctk
import sqlite3
import datetime
import pandas as pd # Tambahan library untuk Excel

# --- KONFIGURASI TEMA VISUAL ---
ctk.set_appearance_mode("light")  
WARNA_CREAM = "#FDF5E6"   
WARNA_COKLAT = "#8B4513"  
WARNA_TEKS = "#3E2723"    

app = ctk.CTk()
app.title("Sistem Kasir - Kedai Kopi Kalcer")
app.geometry("800x500")
app.configure(fg_color=WARNA_CREAM)

keranjang = {} 
total_harga = 0

# --- FUNGSI LOGIKA PROGRAM ---
def tambah_ke_keranjang(id_menu, nama, harga):
    if nama in keranjang:
        keranjang[nama]['qty'] += 1
    else:
        keranjang[nama] = {'id': id_menu, 'harga': harga, 'qty': 1}
    update_struk()

def update_struk():
    global total_harga
    teks_struk.configure(state="normal") 
    teks_struk.delete("0.0", "end")      
    total_harga = 0
    if not keranjang:
        teks_struk.insert("0.0", "Belum ada pesanan...")
    else:
        teks_tampilan = "--- PESANAN SAAT INI ---\n\n"
        for nama, item in keranjang.items():
            subtotal = item['harga'] * item['qty']
            total_harga += subtotal
            teks_tampilan += f"{nama}\n{item['qty']} x Rp{item['harga']} = Rp{subtotal}\n\n"
        teks_struk.insert("0.0", teks_tampilan)
    
    teks_struk.configure(state="disabled") 
    label_total.configure(text=f"Total: Rp {total_harga:,}")

def proses_bayar():
    global keranjang, total_harga
    if not keranjang:
        label_total.configure(text="PILIH MENU DULU!")
        return 
        
    conn = sqlite3.connect('kopi_kalcer.db')
    kursor = conn.cursor()
    waktu_sekarang = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    kursor.execute("INSERT INTO tb_transaksi (tanggal, total_belanja) VALUES (?, ?)", (waktu_sekarang, total_harga))
    for item in keranjang.values():
        kursor.execute("UPDATE tb_menu SET stok = stok - ? WHERE id_menu = ?", (item['qty'], item['id']))
        
    conn.commit()
    conn.close()
    keranjang.clear()
    update_struk()
    label_total.configure(text="PEMBAYARAN BERHASIL!")

# --- FUNGSI BARU: EKSPOR EXCEL ---
def ekspor_excel():
    try:
        conn = sqlite3.connect('kopi_kalcer.db')
        # Menggunakan Pandas untuk membaca tabel SQL
        df = pd.read_sql_query("SELECT * FROM tb_transaksi", conn)
        conn.close()
        
        # Menyimpan DataFrame ke file Excel
        nama_file = f"Laporan_Penjualan_{datetime.datetime.now().strftime('%Y%m%d')}.xlsx"
        df.to_excel(nama_file, index=False)
        
        # Menampilkan notifikasi sukses di GUI
        label_total.configure(text="LAPORAN EXCEL BERHASIL DIBUAT!")
    except Exception as e:
        label_total.configure(text="GAGAL EKSPOR DATA!")

# --- MEMBUAT LAYOUT ---
frame_kiri = ctk.CTkFrame(app, width=500, corner_radius=0, fg_color=WARNA_CREAM)
frame_kiri.pack(side="left", fill="both", expand=True, padx=10, pady=10)

frame_kanan = ctk.CTkFrame(app, width=300, corner_radius=10, fg_color="#F5DEB3") 
frame_kanan.pack(side="right", fill="y", padx=10, pady=10)

# --- BAGIAN KIRI: DAFTAR MENU & TOMBOL EKSPOR ---
judul_menu = ctk.CTkLabel(frame_kiri, text="DAFTAR MENU", font=("Arial", 20, "bold"), text_color=WARNA_TEKS)
judul_menu.pack(pady=10)

def ambil_menu():
    conn = sqlite3.connect('kopi_kalcer.db')
    kursor = conn.cursor()
    kursor.execute("SELECT * FROM tb_menu")
    data = kursor.fetchall()
    conn.close()
    return data

daftar_menu = ambil_menu()
for menu in daftar_menu:
    id_menu, nama, harga, stok = menu
    btn_menu = ctk.CTkButton(
        frame_kiri, 
        text=f"{nama} - Rp{harga}", 
        font=("Arial", 14),
        fg_color=WARNA_COKLAT,
        hover_color="#5C4033",
        height=40,
        command=lambda i=id_menu, n=nama, h=harga: tambah_ke_keranjang(i, n, h)
    )
    btn_menu.pack(pady=5, fill="x", padx=20)

# Tombol Ekspor Laporan (Diletakkan di bagian bawah menu)
btn_ekspor = ctk.CTkButton(
    frame_kiri, 
    text="📥 UNDUH LAPORAN PENJUALAN (EXCEL)", 
    font=("Arial", 12, "bold"),
    fg_color="#A0522D", # Warna Sienna
    hover_color="#800000",
    height=40,
    command=ekspor_excel
)
btn_ekspor.pack(side="bottom", pady=20, fill="x", padx=20)

# --- BAGIAN KANAN: AREA PESANAN ---
judul_pesanan = ctk.CTkLabel(frame_kanan, text="PESANAN SAAT INI", font=("Arial", 16, "bold"), text_color=WARNA_TEKS)
judul_pesanan.pack(pady=10)

teks_struk = ctk.CTkTextbox(frame_kanan, width=250, height=300, font=("Courier", 12))
teks_struk.pack(padx=10, pady=5)
teks_struk.insert("0.0", "Belum ada pesanan...")
teks_struk.configure(state="disabled") 

label_total = ctk.CTkLabel(frame_kanan, text="Total: Rp 0", font=("Arial", 18, "bold"), text_color=WARNA_TEKS)
label_total.pack(pady=10)

btn_bayar = ctk.CTkButton(
    frame_kanan, 
    text="BAYAR", 
    font=("Arial", 16, "bold"),
    fg_color="#2E8B57", 
    hover_color="#1E5631",
    height=50,
    command=proses_bayar 
)
btn_bayar.pack(pady=10, fill="x", padx=20)

app.mainloop()