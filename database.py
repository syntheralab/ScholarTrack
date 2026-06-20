import sqlite3

conn = sqlite3.connect("scholar_track.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS mahasiswa (
    nim TEXT PRIMARY KEY,
    nama TEXT,
    password TEXT,
    ipk REAL,
    penghasilan INTEGER,
    tanggungan INTEGER,
    skor_akhir REAL,
    status_seleksi TEXT
)
""")

conn.commit()
conn.close()

print("Database berhasil dibuat!")