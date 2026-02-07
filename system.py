from datetime import datetime, date
from flask import Flask, jsonify, request

app = Flask(__name__)

API_VERSION = "v1"
SCORE_THRESHOLD = 70

def evaluate(payload):
    errors = []
    score = 100

    # 1️⃣ Walidacja pól
    required = ["country", "fuel", "price", "date"]
    for field in required:
        if field not in payload:
            errors.append(f"Brak pola: {field}")
            score -= 30

    if errors:
        return finalize(score, errors)

    # 2️⃣ Typy i wartości
    try:
        price = float(payload["price"])
    except Exception:
        errors.append("Cena nie jest liczbą")
        score -= 30
        return finalize(score, errors)

    if price <= 0:
        errors.append("Cena <= 0")
        score -= 40

    if not (1 <= price <= 20):
        errors.append("Cena poza zakresem 1–20")
        score -= 20

    # 3️⃣ Data
    try:
        d = date.fromisoformat(payload["date"])
    except Exception:
        errors.append("Nieprawidłowy format daty (YYYY-MM-DD)")
        score -= 20
        return finalize(score, errors)

    if d > date.today():
        errors.append("Data z przyszłości")
        score -= 20

    return finalize(score, errors)

def finalize(score, errors):
    decision = "TAK" if score >= SCORE_THRESHOLD and not errors else "NIE"
    log_decision(score, decision, errors)
    return {
        "decision": decision,
        "score": max(score, 0),
        "errors": errors,
        "version": API_VERSION,
        "timestamp": datetime.utcnow().isoformat()
    }

def log_decision(score, decision, errors):
    with open("log.txt", "a", encoding="utf-8") as log:
        log.write(
            f"{datetime.now()} | DECISION | SCORE={score} | DECYZJA={decision} | {errors}\n"
        )
@app.route("/")
def home():
    return {
        "service": "Decision Engine API",
        "status": "running",
        "version": "v1",
        "endpoints": {
            "decision": "POST /decision"
        }
    }

@app.route("/decision", methods=["POST"])
def decision_endpoint():
    payload = request.get_json(silent=True)
    if not payload:
        return jsonify({
            "decision": "NIE",
            "score": 0,
            "errors": ["Brak JSON w body"],
            "version": API_VERSION,
            "timestamp": datetime.utcnow().isoformat()
        }), 400

    return jsonify(evaluate(payload))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)



