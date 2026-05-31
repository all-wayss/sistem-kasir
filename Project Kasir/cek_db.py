import sqlite3

# Membuka koneksi ke database yang baru saja dibuat
conn = sqlite3.connect('kopi_kalcer.db')
kursor = conn.cursor()

# Mengambil semua data dari tabel tb_menu
kursor.execute("SELECT * FROM tb_menu")
semua_menu = kursor.fetchall()

print("--- DAFTAR MENU KEDAI KOPI ---")
print("ID | Nama Menu | Harga | Stok")
print("-" * 40)

# Menampilkan data satu per satu ke layar
for menu in semua_menu:
    print(f"{menu[0]} | {menu[1]} | Rp{menu[2]} | {menu[3]}")

# Menutup koneksi
conn.close()