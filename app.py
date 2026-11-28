# Servidor opcional (IBM Code Engine / Docker). En GitHub Pages no se usa:
# Pages sirve index.html directamente desde la raíz del repo.
import os

from flask import Flask, send_file

app = Flask(__name__)
INDEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")


@app.route("/")
def index():
    resp = send_file(INDEX, max_age=3600)
    resp.headers["Cache-Control"] = "public, max-age=3600"
    return resp


@app.route("/healthz")
def healthz():
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
