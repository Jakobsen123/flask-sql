from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "heter_sindre"

def get_conn():
    return mysql.connector.connect(
        host="localhost",
        user="jakob",
        password="jakob",
        database="login",
    )

@app.route("/")
def index():
    return render_template("index.html", name=session.get("username"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form["user"]
        password = request.form["password"]

        conn = get_conn()
        c = conn.cursor()
        c.execute(
            "SELECT brukernavn FROM brukere WHERE brukernavn = %s AND passord = %s",
            (name, password),
        )
        user = c.fetchone()
        conn.close()

        if not user:
            return render_template("login.html", error="Feil brukernavn eller passord")

        session["username"] = user[0]
        return redirect(url_for("index"))

    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        conn = get_conn()
        c = conn.cursor()
        c.execute(
            "INSERT INTO brukere (brukernavn, passord, email) VALUES (%s, %s, %s)",
            (username, password, email),
        )
        conn.commit()
        conn.close()

        session["username"] = username
        return redirect(url_for("index"))

    return render_template("signup.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run()