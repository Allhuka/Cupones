from flask import Flask, request, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)  # 👈 habilita CORS

# Lista de premios con pesos (probabilidades)
# (premio, peso) → el peso indica la "frecuencia relativa"
premios = [
    ("TATUAJE GRATIS", 1),        # ~1%
    ("60% DESCUENTO", 4),         # ~4%
    ("FIGURA COLECCIONABLE", 5),  # ~5%
    ("50% DESCUENTO", 10),        # ~10%
    ("40% DESCUENTO", 12),        # ~15%
    ("30% DESCUENTO", 15),        # ~20%
    ("20% DESCUENTO", 20),        # ~20%
    ("10% DESCUENTO", 33)         # ~25%
]

# Diccionario para registrar qué código ya fue usado
codigos_usados = {}

# Función para elegir premio con probabilidades
def elegir_premio():
    opciones = []
    for premio, peso in premios:
        opciones.extend([premio] * peso)
    return random.choice(opciones)

@app.route("/", methods=["GET"])
def salud():
    return "OK", 200

@app.route("/api", methods=["GET"])
def api():
    code = request.args.get("code")

    if not code:
        return jsonify({"error": "Falta el código QR"}), 400

    # Si el código ya se usó → devolvemos el mismo premio
    if code in codigos_usados:
        return jsonify({
            "code": code,
            "premio": codigos_usados[code],
            "mensaje": "Ya reclamaste tu premio"
        }), 200

    # Elegir un premio con probabilidades
    premio = elegir_premio()
    codigos_usados[code] = premio

    return jsonify({
        "code": code,
        "premio": premio,
        "mensaje": "¡Felicidades! Redime tu premio @ka.allu_"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

