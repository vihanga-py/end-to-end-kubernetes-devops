from flask import Flask
import os
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "message": os.getenv("APP_MESSAGE", "Hello k8s"),
        "hostname": socket.gethostname()
    }

@app.route("/health")
def health():
    return "OK", 200

@app.route("/work")
def work():
    result = sum(i * i for i in range(100000))
    return {"result": result}