import sqlite3

conn = sqlite3.connect("data_presensi.db")
cursor = conn.cursor()
print("=== DATA PRESENSI MAHASISWA ===")
try:
   
    cursor.execute("SELECT * FROM tabel_presensi")
    data = cursor.fetchall()

   
    if not data:
        print("Belum ada data presensi yang tersimpan.")
    else:
        for nomor, row in enumerate(data, start=1):
            print(f"{nomor}. Nama: {row[0]} | NIM: {row[1]} | Kode: {row[2]}")

except sqlite3.OperationalError:
    print("Tabel atau database belum terbentuk. Silakan isi presensi terlebih dahulu.")

conn.close()
print("===============================")