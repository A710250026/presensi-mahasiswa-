import sqlite3
# Ganti presensi.db menjadi presensi_baru.db
conn = sqlite3.connect("presensi_baru.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS presensi (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT NOT NULL,
    nim TEXT NOT NULL,
    kode_absensi TEXT NOT NULL
)
""")

conn.commit()
conn.close()