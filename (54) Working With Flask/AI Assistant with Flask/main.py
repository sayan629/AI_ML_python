from flask import Flask, render_template
import os
from dotenv import load_dotenv
from openai import OpenAI

app = Flask(__name__)

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/ask")
def ask():
    return ""

@app.route("/summarize")
def summarize():
    return ""


if __name__ == "__main__":
    app.run(debug=True)