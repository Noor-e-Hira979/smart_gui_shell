from flask import Flask, request, jsonify, render_template
from shell_engine import run_command
from analytics import get_stats
from auto_suggest import suggest
from safe_mode import toggle_safe_mode

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/run", methods=["POST"])
def run():
    cmd = request.json["command"]
    return jsonify({"output": run_command(cmd)})

@app.route("/suggest")
def suggestions():
    q = request.args.get("q", "")
    return jsonify(suggest(q))

@app.route("/analytics")
def analytics():
    return jsonify(get_stats())

@app.route("/safe")
def safe():
    return jsonify({"enabled": toggle_safe_mode()})

if __name__ == "__main__":
    app.run(debug=True)
