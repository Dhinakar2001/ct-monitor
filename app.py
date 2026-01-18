from flask import Flask, jsonify
from monitor import run_monitor

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "ok",
        "results": run_monitor()
    })
