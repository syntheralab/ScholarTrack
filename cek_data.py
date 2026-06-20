import sqlite3

conn = sqlite3.connect("scholar_track.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM mahasiswa")

data = cursor.fetchall()

for row in data:
    print(row)

conn.close()