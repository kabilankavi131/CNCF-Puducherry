import os
import socket

from flask import Flask, redirect, render_template, url_for

app = Flask(__name__)
stage = os.getenv("STAGE", "Local")
host = socket.gethostname()
cheers = 0


@app.get("/")
def home():
    return render_template("index.html", stage=stage, host=host, cheers=cheers)


@app.post("/cheer")
def cheer():
    # Deliberately temporary. Use one worker for this lesson.
    global cheers
    cheers += 1
    return redirect(url_for("home"), code=303)


@app.get("/health")
def health():
    return {"status": "ok", "stage": stage, "host": host}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
