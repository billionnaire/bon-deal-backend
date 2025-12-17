from flask import Flask, jsonify, request
from flask_cors import CORS
from services.comparator import compare_prices
import os

app = Flask(__name__)
cors_origins = os.getenv("CORS_ORIGINS")
if cors_origins:
    allowed = [o.strip() for o in cors_origins.split(",") if o.strip()]
    CORS(app, resources={r"/api/*": {"origins": allowed}})
else:
    CORS(app)

@app.route("/")
def root():
    return jsonify({"status": "ok"}), 200

@app.route("/api/search")
def search():
    q = request.args.get("q")
    if not q:
        return jsonify({"error": "Mot-clé requis"}), 400
    return jsonify(compare_prices(q))

if __name__ == "__main__":
    app.run(debug=True)
