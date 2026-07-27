from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("resume.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS resumes
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT, email TEXT, phone TEXT,
                  summary TEXT, skills TEXT,
                  experience TEXT, education TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        summary = request.form["summary"]
        skills = request.form["skills"]
        experience = request.form["experience"]
        education = request.form["education"]

        conn = sqlite3.connect("resume.db")
        c = conn.cursor()
        c.execute("INSERT INTO resumes (name, email, phone, summary, skills, experience, education) VALUES (?, ?, ?, ?, ?, ?, ?)",
                  (name, email, phone, summary, skills, experience, education))
        conn.commit()
        conn.close()

        return redirect(url_for("list_resumes"))

    return render_template("index.html")

@app.route("/resumes")
def list_resumes():
    conn = sqlite3.connect("resume.db")
    c = conn.cursor()
    c.execute("SELECT * FROM resumes")
    resumes = c.fetchall()
    conn.close()
    return render_template("list.html", resumes=resumes)

if __name__ == "__main__":
    app.run(debug=True)
