import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, jsonify
import monitor

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "ok",
        "results": monitor.run_monitor()
    })

