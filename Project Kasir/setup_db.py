import sqlite3

# Membuat koneksi ke database (file kopi_kalcer.db akan otomatis dibuat jika belum ada)
conn = sqlite3.connect('kopi_kalcer.db')
kursor = conn.cursor()

# Membuat Tabel Menu
kursor.execute('''
CREATE TABLE IF NOT EXISTS tb_menu (
    id_menu INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_menu TEXT NOT NULL,
    harga INTEGER NOT NULL,
    stok INTEGER NOT NULL
)
''')

# Membuat Tabel Transaksi
kursor.execute('''
CREATE TABLE IF NOT EXISTS tb_transaksi (
    id_transaksi INTEGER PRIMARY KEY AUTOINCREMENT,
    tanggal TEXT NOT NULL,
    total_belanja INTEGER NOT NULL
)
''')

# Memasukkan data awal (dummy) ke tabel menu
kursor.execute("INSERT INTO tb_menu (nama_menu, harga, stok) VALUES ('Kopi Susu Gula Aren', 20000, 50)")
kursor.execute("INSERT INTO tb_menu (nama_menu, harga, stok) VALUES ('Americano Vintage', 18000, 30)")
kursor.execute("INSERT INTO tb_menu (nama_menu, harga, stok) VALUES ('Latte Karamel', 25000, 20)")

# Menyimpan perubahan dan menutup koneksi
conn.commit()
conn.close()

print("Database 'kopi_kalcer.db' beserta tabel berhasil dibuat!")