from pathlib import Path

from flask import Flask, send_file

app = Flask(__name__)
HERE = Path(__file__).parent


@app.route("/")
def home():
    return send_file(HERE / "index.html")


@app.route("/Akansha_Santu_Resume.pdf")
def resume():
    return send_file(HERE / "Akansha_Santu_Resume.pdf")
