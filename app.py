"#Archivo para la api de signo zodiacal" 
from datetime import datetime, date
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({'message': 'Bienvenido a la API del grupo 6 de la materia de tratamiento de datos' })

SIGNOS = [
    ("Capricornio", ((12, 22), (12, 31))),
    ("Acuario", ((1, 20), (2, 18))),
    ("Piscis", ((2, 19), (3, 20))),
    ("Aries", ((3, 21), (4, 19))),
    ("Tauro", ((4, 20), (5, 20))),
    ("Géminis", ((5, 21), (6, 20))),
    ("Cáncer", ((6, 21), (7, 22))),
    ("Leo", ((7, 23), (8, 22))),
    ("Virgo", ((8, 23), (9, 22))),
    ("Libra", ((9, 23), (10, 22))),
    ("Escorpio", ((10, 23), (11, 21))),
    ("Sagitario", ((11, 22), (12, 21))),
    ("Capricornio", ((1, 1), (1, 19)))  # tramo de enero
]


def zodiac_for(month: int, day: int):
    for nombre, ((m1, d1), (m2, d2)) in SIGNOS:
        if (month > m1 or (month == m1 and day >= d1)) and (month < m2 or (month == m2 and day <= d2)):
            rango = f"{m1:02d}-{d1:02d} — {m2:02d}-{d2:02d}"
            return nombre, rango
    return "Desconocido", "--"


@app.route("/api/zodiac", methods=["POST"])
def zodiac():
    data = request.get_json()
    if not data or "date" not in data:
        return jsonify({"error": "Debes enviar un campo 'date' en formato YYYY-MM-DD."}), 400

    try:
        dt = datetime.strptime(data["date"], "%Y-%m-%d").date()
    except ValueError:
        return jsonify({"error": "Formato de fecha inválido. Usa YYYY-MM-DD."}), 400

    sign, rango = zodiac_for(dt.month, dt.day)
    return jsonify({
        "date": dt.isoformat(),
        "sign": sign,
        "range": rango
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@app.route("/api/info", methods=["GET"])
def info():
    return jsonify({"nombre": "Prediccion de Signo Zodiacal",
                    "version": "1.0",
                    "descripcion": "Esta es una api , en cual te dice que sigo zodiacla eres, deacuerdo a tu fecha de nacimiento",
                    "autores": "Calvopina Tipan Steve Alexander, Parrales Cabrera Geoconda Daniela, Robinson Casierra Ray Ricardo"
                    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081, debug=True)
