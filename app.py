from flask import Flask, request, jsonify
import random

app = Flask(__name__)

premios = [
    "TATUAJE GRATIS",
    "60% DESCUENTO",
    "FIGURA COLECCIONABLE",
    "50% DESCUENTO",
    "40% DESCUENTO",
    "30% DESCUENTO",
    "20% DESCUENTO",
    "10% DESCUENTO"
]

codigos_usados = {}

@app.route("/", methods=["GET"])
def salud():
    return "OK", 200

@app.route("/api", methods=["GET"])
def api():
    code = request.args.get("code")

    if not code:
        return jsonify({"error": "Falta el código QR"}), 400

    if code in codigos_usados:
        return jsonify({
            "code": code,
            "premio": codigos_usados[code],
            "mensaje": "Ya reclamaste tu premio"
        }), 200

    premio = random.choice(premios)
    codigos_usados[code] = premio

    return jsonify({
        "code": code,
        "premio": premio,
        "mensaje": "¡Felicidades! Raspa y gana"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

