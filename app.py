from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        nim = request.form["nim"]
        nama = request.form["nama"]
        password = request.form["password"]

        ipk = float(request.form["ipk"])
        penghasilan = int(request.form["penghasilan"])
        tanggungan = int(request.form["tanggungan"])

        if ipk < 0 or ipk > 4:
            return "IPK harus antara 0 sampai 4"

        if penghasilan < 0:
            return "Penghasilan tidak boleh negatif"

        if tanggungan < 0:
            return "Jumlah tanggungan tidak boleh negatif"

        conn = sqlite3.connect("scholar_track.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO mahasiswa
        (nim, nama, password, ipk, penghasilan, tanggungan)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (nim, nama, password, ipk, penghasilan, tanggungan))

        conn.commit()
        conn.close()

        return "Data berhasil disimpan!"

    return render_template("register.html")

if __name__ == "__main__":
    app.run(debug=True)