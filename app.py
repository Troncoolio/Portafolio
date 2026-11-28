from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    resp = app.make_response(render_template("index.html"))
    # Deja que el navegador / CDN reutilicen la página una hora
    resp.headers["Cache-Control"] = "public, max-age=3600"
    return resp


@app.route("/healthz")
def healthz():
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
