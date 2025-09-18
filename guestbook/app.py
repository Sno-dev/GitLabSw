from flask import Flask, render_template, request, session, redirect, url_for
from datetime import datetime
import os

app = Flask(__name__)
# For production use a secure secret (e.g., from environment variable)
app.secret_key = os.environ.get("FLASK_SECRET", "dev-secret-key")

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/sign", methods=["GET", "POST"])
def sign():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name:
            # simple client-side validation is recommended too
            return render_template("sign.html", error="Please enter a name.", name=name)
        entry = {
            "name": name,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        guestbook = session.get("guestbook", [])
        # latest entries first
        guestbook.insert(0, entry)
        session["guestbook"] = guestbook
        return redirect(url_for("guestbook"))
    return render_template("sign.html")

@app.route("/guestbook")
def guestbook():
    guestbook = session.get("guestbook", [])
    return render_template("guestbook.html", guestbook=guestbook)

@app.route("/clear", methods=["POST", "GET"])
def clear():
    # Clear guestbook from session
    session.pop("guestbook", None)
    return redirect(url_for("guestbook"))

if __name__ == "__main__":
    # debug True for development only
    app.run(debug=True)
