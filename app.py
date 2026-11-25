from flask import Flask
from monitor import get_system_health

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to our DevOps Project Version 2"

@app.route("/health")
def health():
    return {"status": "healthy"}

@app.route("/metrics")
def metrics():
    return get_system_health()

@app.route("/version")
def version():
    return {"version": "2.0"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
