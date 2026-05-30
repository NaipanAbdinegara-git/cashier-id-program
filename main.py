import sqlite3
from func import tambahkan_barang, tambah_terjual, kurangi_stok, edit_harga, edit_stok, lanjutkan

while True:
    print("================================")
    print("=  KASIR TOKO RITEL MAJU JAYA  =")
    print("================================")
    print("1. Tambah Barang Baru")
    print("2. Ganti/Ubah Stok")
    print("3. Ganti/Ubah Harga")
    print("4. Proses Pembelian Customer")
    print("5. Analisis Penjualan Saat Ini")
    print("6. Cek Nomor Etalase Barang")
    try:
        pilihan = int(input("> "))
        if pilihan == 1:
            print("================================")
            print("=      Tambah Barang Baru      =")
            print("================================")
            nama_barang = str(input("Masukkan Nama Barang: "))
            harga_barang = int(input("Masukkan Harga Barang: "))
            stok_barang = int(input("Masukkan Stok Barang: "))
            tambahkan_barang(nama_barang, harga_barang, stok_barang)
            print(f"Barang {nama_barang}, berhasil masuk database!")
            lanjutkan()
        elif pilihan == 2:
            id_barang = int(input("Masukkan Nomor Etalase Barang: "))
            stok_barang = int(input("Masukkan Stok Barang Terbaru: "))
            edit_stok(id_barang, stok_barang)
            print(f"Berhasil mengubah stok dari barang {id_barang} menjadi {stok_barang}.")
            lanjutkan()
        elif pilihan == 3:
            id_barang = int(input("Masukkan Nomor Etalase Barang: "))
            harga_barang = int(input("Masukkan Harga Barang Terbaru: "))
            print(f"Berhasil mengganti harga barang dengan harga {harga_barang}")
            edit_harga(id_barang, harga_barang)
            lanjutkan()
        elif pilihan == 4:
            print("================================")
            print("= PROSESING PEMBELIAN KUSTOMER =")
            print("================================")
            id_barang = int(input("Masukkan Nomor Etalase Barang: "))
            total_barang = int(input("Total Barang Yang Dibeli Kustomer: "))
            conn = sqlite3.connect("database-toko.db")
            cursor = conn.cursor()
            query = "SELECT stok_barang FROM tb_produk_toko WHERE id = ?"
            cursor.execute(query, (id_barang,))
            barang_ada = cursor.fetchone()
            conn.close()
            if barang_ada is not None:
                if barang_ada[0] >= total_barang:
                    kurangi_stok(id_barang, total_barang)
                    tambah_terjual(id_barang, total_barang)
                    print("Transaksi berhasil!")
                    lanjutkan()
                else:
                    print("Oops, Barang kehabisan stok di etalase!")
                    lanjutkan()
            else:
                print("Barang Tidak ditemukan, pastikan nomor etalase barang benar.")
        elif pilihan == 5:
            print("================================")
            print("=      ANALISIS PEMASUKAN      =")
            print("================================")
            conn = sqlite3.connect("database-toko.db")
            cursor = conn.cursor()
            query = """
SELECT id, barang_terjual FROM tb_statistik_penjualan
"""
            query2 = """
SELECT id, harga_barang FROM tb_produk_toko
"""
            cursor.execute(query)
            stok_terjual = cursor.fetchall()
            cursor.execute(query2)
            harga_barang = cursor.fetchall()
            temp_stok = 0
            temp_id = 0
            for i in stok_terjual:
                id, stok = i[0], i[1]
                if stok > temp_stok:
                    temp_stok = stok
                    temp_id = id
                else:
                    continue
            query3 = """
select nama_barang FROM tb_produk_toko WHERE id = ?
"""
            cursor.execute(query3, (temp_id,))
            nama_barang = cursor.fetchall()
            print(f"Barang terjual banyak adalah {nama_barang[0][0]}, dengan total {temp_stok} stok terjual.")
            conn.close()
            lanjutkan()
        elif pilihan == 6:
            print("================================")
            print("=     NOMOR ETALASE BARANG     =")
            print("================================")
            conn = sqlite3.connect("database-toko.db")
            cursor = conn.cursor()
            query = """
SELECT id, nama_barang FROM tb_produk_toko ORDER BY id ASC
"""
            cursor.execute(query)
            list_barang = cursor.fetchall()
            for i in list_barang:
                print(f"ID: {i[0]}, NAMA: {i[1]}")
            conn.close()
            lanjutkan()

    except ValueError:
        print("\nPilihan tidak valid!") 
    except KeyboardInterrupt:
        print("\nProgram dihentikan.")
        break
    except Exception as e:
        print(f"\nTerjadi kesalahan. Error: {e}")
        break