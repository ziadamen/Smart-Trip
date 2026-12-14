from flask import Flask, render_template, request, jsonify
from pathlib import Path
import json
from algorithms.optimizer import compare_algorithms
from algorithms.greedy import greedy_plan
from algorithms.backtracking import backtracking_plan

app = Flask(__name__)
ROOT = Path(__file__).parent

def load_attractions():
    return json.loads((ROOT / "data" / "attractions.json").read_text(encoding="utf-8"))

@app.route("/")
def index():
    data = load_attractions()
    cities = sorted({x["city"] for x in data})
    return render_template("index.html", cities=cities, attractions=data)

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "service": "Smart Trip API"})

@app.get("/api/destinations")
def destinations():
    return jsonify(sorted({x["city"] for x in load_attractions()}))

@app.get("/api/attractions")
def attractions_api():
    data = load_attractions()
    city = request.args.get("city")
    category = request.args.get("category")
    if city:
        data = [x for x in data if x["city"] == city]
    if category:
        data = [x for x in data if x["category"] == category]
    return jsonify(data)

@app.post("/api/plan")
def plan():
    payload = request.get_json(silent=True) or {}
    city = payload.get("city")
    try:
        budget = float(payload.get("budget"))
        hours = float(payload.get("available_time"))
    except (TypeError, ValueError):
        return jsonify({"error": "Budget and available_time must be numbers."}), 400
    if not city or budget < 0 or hours <= 0:
        return jsonify({"error": "Choose a city, a non-negative budget and a positive time limit."}), 400

    categories = payload.get("categories") or []
    data = [x for x in load_attractions() if x["city"] == city]
    if categories:
        data = [x for x in data if x["category"] in categories]

    strategy = payload.get("strategy", "compare")
    if strategy == "greedy":
        result = {"greedy": greedy_plan(data, budget, hours)}
    elif strategy == "backtracking":
        result = {"backtracking": backtracking_plan(data, budget, hours)}
    else:
        result = compare_algorithms(data, budget, hours)
    result["success"] = True
    result["city"] = city
    result["budget"] = budget
    result["available_time"] = hours
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
