from flask import Flask, render_template, jsonify, request, redirect, session
import firebase_admin
from firebase_admin import credentials, firestore
import os
import json
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# ================= FIREBASE INIT =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
cred = credentials.Certificate(os.path.join(BASE_DIR, "firebase_key.json"))
firebase_admin.initialize_app(cred)
db = firestore.client()

# ================= CONFIG =================
ADMIN_EMAIL = "admin@maxrobo.in"

# ================= PAGES =================
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/projects")
def projects():
    return render_template("projects.html")

@app.route("/project/<pid>")
def project_detail(pid):
    project = db.collection("projects").document(pid).get()
    return render_template("project_detail.html",
                           project=project.to_dict(),
                           pid=pid)

@app.route("/checkout/<pid>")
def checkout(pid):
    project = db.collection("projects").document(pid).get()
    return render_template("checkout.html",
                           project=project.to_dict(),
                           pid=pid)

@app.route("/anydesk/<pid>")
def anydesk(pid):
    return render_template("anydesk.html", pid=pid)

@app.route("/contact")
def contact():
    return render_template("contact.html")

# ================= LOGIN =================
@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/signup")
def signup():
    return render_template("signup.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/login", methods=["POST"])
def login_post():
    email = request.form["email"]

    if email == ADMIN_EMAIL:
        session["admin_logged_in"] = True
        return redirect("/admin")

    return "Unauthorized", 401

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

# ================= ADMIN =================
@app.route("/admin")
def admin():
    if not session.get("admin_logged_in"):
        return redirect("/login")

    orders = db.collection("orders").stream()
    return render_template("admin.html",
                           orders=[o.to_dict() for o in orders])

# ================= API =================
@app.route("/api/projects")
def api_projects():
    projects = []
    docs = db.collection("projects").stream()
    for d in docs:
        p = d.to_dict()
        p["id"] = d.id
        projects.append(p)
    return jsonify(projects)

@app.route("/api/order", methods=["POST"])
def api_order():
    data = request.json
    db.collection("orders").add(data)
    return jsonify({"status": "success"})

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)