# Servidor opcional (IBM Code Engine / Docker). En GitHub Pages no se usa:
# Pages sirve index.html directamente desde la raíz del repo.
import os

from flask import Flask, send_file

app = Flask(__name__)
BASE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(BASE, "index.html")


@app.route("/")
def index():
    resp = send_file(INDEX, max_age=3600)
    resp.headers["Cache-Control"] = "public, max-age=3600"
    return resp


@app.route("/avatar.jpg")
def avatar():
    return send_file(os.path.join(BASE, "avatar.jpg"), max_age=86400)


@app.route("/healthz")
def healthz():
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
