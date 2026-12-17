from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
    return "Welcome to Local DevOps Project!"
@app.route("/health")
def health():
    return {"status": "healthy"}
@app.route("/version")
def version():
    return {"version": "1.0.0"}
