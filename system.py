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
from flask import render_template_string

@app.route("/panel")
def panel():
    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Decision Engine – Test Panel</title>
</head>
<body style="font-family: Arial; max-width: 600px; margin: 40px auto;">
    <h2>Decision Engine – Test Panel</h2>

    <label>Country:</label><br>
    <input id="country" value="Poland"><br><br>

    <label>Fuel:</label><br>
    <input id="fuel" value="PB95"><br><br>

    <label>Price:</label><br>
    <input id="price" type="number" step="0.01" value="6.45"><br><br>

    <label>Date:</label><br>
    <input id="date" type="date"><br><br>

    <button onclick="send()">Sprawdź</button>

    <pre id="result" style="margin-top:20px; background:#f4f4f4; padding:10px;"></pre>

    <script>
        function send() {
            fetch("/decision", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    country: document.getElementById("country").value,
                    fuel: document.getElementById("fuel").value,
                    price: document.getElementById("price").value,
                    date: document.getElementById("date").value
                })
            })
            .then(r => r.json())
            .then(data => {
                document.getElementById("result").textContent =
                    JSON.stringify(data, null, 2);
            });
        }
    </script>
</body>
</html>
    """)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)




