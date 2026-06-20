import sqlite3

conn = sqlite3.connect("scholar_track.db")
cursor = conn.cursor()

cursor.execute("DELETE FROM mahasiswa WHERE tanggungan < 0")

conn.commit()
conn.close()

print("Data tidak valid berhasil dihapus")