from flask import Flask, jsonify, send_from_directory
import psycopg2

app = Flask(__name__, static_folder="static")

# Podaci za povezivanje na bazu (isti kao u docker-compose.yml)
DB = dict(host="localhost", port=5433, dbname="parkovi",
          user="student", password="student123")


def konekcija():
    return psycopg2.connect(**DB)


@app.route("/")
def pocetna():
    return send_from_directory("static", "index.html")


@app.route("/api/test")
def test():
    # Provjera da backend vidi bazu i da je PostGIS ukljucen
    with konekcija() as k, k.cursor() as c:
        c.execute("SELECT postgis_version();")
        verzija = c.fetchone()[0]
    return jsonify(status="ok", postgis=verzija)


if __name__ == "__main__":
    app.run(debug=True)
