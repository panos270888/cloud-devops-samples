from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(service="demo-api", status="ok")


@app.get("/health")
def health():
    return jsonify(status="healthy"), 200


@app.get("/add/<int:a>/<int:b>")
def add(a: int, b: int):
    return jsonify(result=a + b)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
