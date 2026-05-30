import sqlite3

connection = sqlite3.connect("database-toko.db")
cursor = connection.cursor()

query1 = """
CREATE TABLE IF NOT EXISTS tb_produk_toko ( 
id INTEGER PRIMARY KEY AUTOINCREMENT,
nama_barang TEXT UNIQUE,
harga_barang INTEGER,
stok_barang INTEGER
)
"""

query2 = """
CREATE TABLE IF NOT EXISTS tb_statistik_penjualan ( 
id INTEGER PRIMARY KEY AUTOINCREMENT,
nama_barang TEXT UNIQUE,
barang_terjual INTEGER
)
"""

cursor.execute(query1)
cursor.execute(query2)
connection.commit()
connection.close()