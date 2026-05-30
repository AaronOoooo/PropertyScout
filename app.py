from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Property Scout</h1>
    <p>Chicago property exploration screener.</p>
    <p>Version: v0.0.1</p>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)