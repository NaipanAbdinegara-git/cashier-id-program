import sqlite3

def tambahkan_barang(nama, harga, stok):
    conn = sqlite3.connect("database-toko.db")
    cursor = conn.cursor()
    query1 = """
INSERT INTO tb_produk_toko (nama_barang, harga_barang, stok_barang) 
VALUES (?, ?, ?);
"""
    query2 = """
INSERT INTO tb_statistik_penjualan (nama_barang, barang_terjual)
VALUES (?, 0)
"""
    cursor.execute(query1, (nama, harga, stok))
    cursor.execute(query2, (nama,))
    conn.commit()
    conn.close()

def tambah_terjual(id, terjual):
    conn = sqlite3.connect("database-toko.db")
    cursor = conn.cursor()
    query = """
UPDATE tb_statistik_penjualan
SET barang_terjual = barang_terjual + ?
WHERE id = ?;
"""
    cursor.execute(query, (terjual, id))
    conn.commit()
    conn.close()

def kurangi_stok(id, stok):
    conn = sqlite3.connect("database-toko.db")
    cursor = conn.cursor()
    query = """
UPDATE tb_produk_toko
SET stok_barang = stok_barang - ?
WHERE id = ?;
"""
    cursor.execute(query, (stok, id))
    conn.commit()
    conn.close()

def edit_harga(id, harga):
    conn = sqlite3.connect("database-toko.db")
    cursor = conn.cursor()
    query = """
UPDATE tb_produk_toko
SET harga_barang = ?
WHERE id = ?;
"""
    cursor.execute(query, (harga, id))
    conn.commit()
    conn.close()

def edit_stok(id, stok):
    conn = sqlite3.connect("database-toko.db")
    cursor = conn.cursor()
    query = """
UPDATE tb_produk_toko
SET stok_barang = ?
WHERE id = ?;
"""
    cursor.execute(query, (stok, id))
    conn.commit()
    conn.close()

def lanjutkan():
    pilihan = str(input("Lanjutkan? (Y/N): "))
    if pilihan.lower() == "y":
        print("")
    else:
        exit()