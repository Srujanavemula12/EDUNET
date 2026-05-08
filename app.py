from flask import Flask, render_template, request, redirect, session
import sqlite3
import random

import random
import os
print("DB USED BY FLASK:", os.path.abspath("database.db"))

QUESTIONS = [
    {"q": "What is Python?", "options": ["Programming Language", "Snake", "Car", "OS"], "answer": "Programming Language"},
    {"q": "Which keyword is used to define function in Python?", "options": ["func", "define", "def", "function"], "answer": "def"},
    {"q": "Which symbol is used for comments in Python?", "options": ["//", "#", "/* */", "<!-- -->"], "answer": "#"},
    {"q": "HTML stands for?", "options": ["Hyper Text Markup Language", "High Text Machine Language", "Hyperlinks Text Mark Language", "None"], "answer": "Hyper Text Markup Language"},
    {"q": "CSS is used for?", "options": ["Styling", "Logic", "Database", "Hosting"], "answer": "Styling"},
    {"q": "Which tag is used for hyperlink?", "options": ["<link>", "<a>", "<href>", "<url>"], "answer": "<a>"},
    {"q": "Which database is lightweight?", "options": ["MySQL", "Oracle", "SQLite", "PostgreSQL"], "answer": "SQLite"},
    {"q": "Flask is written in?", "options": ["Java", "Python", "C", "PHP"], "answer": "Python"},
    {"q": "Which HTTP method is used to submit forms?", "options": ["GET", "POST", "PUT", "DELETE"], "answer": "POST"},
    {"q": "What does CPU stand for?", "options": ["Central Processing Unit", "Control Program Unit", "Computer Personal Unit", "Central Power Unit"], "answer": "Central Processing Unit"},

    {"q": "Which loop is used when iterations are known?", "options": ["for", "while", "do while", "repeat"], "answer": "for"},
    {"q": "Which data type stores true/false?", "options": ["int", "string", "boolean", "float"], "answer": "boolean"},
    {"q": "Which operator is used for equality?", "options": ["=", "==", "!=", "<="], "answer": "=="},
    {"q": "Which company developed Java?", "options": ["Microsoft", "Sun Microsystems", "Google", "IBM"], "answer": "Sun Microsystems"},
    {"q": "Which tag is used for image?", "options": ["<img>", "<image>", "<pic>", "<src>"], "answer": "<img>"},
    {"q": "Which language is used for backend?", "options": ["HTML", "CSS", "Python", "Bootstrap"], "answer": "Python"},
    {"q": "Which framework is lightweight?", "options": ["Django", "Flask", "Spring", "Laravel"], "answer": "Flask"},
    {"q": "Which is NOT a programming language?", "options": ["Python", "Java", "HTML", "Oracle"], "answer": "Oracle"},
    {"q": "What does RAM stand for?", "options": ["Random Access Memory", "Read Access Memory", "Run Access Memory", "Rapid Access Memory"], "answer": "Random Access Memory"},
    {"q": "Which OS is open source?", "options": ["Windows", "Linux", "Mac", "DOS"], "answer": "Linux"},

    {"q": "Which tag creates table row?", "options": ["<tr>", "<td>", "<th>", "<table>"], "answer": "<tr>"},
    {"q": "Which protocol is used for web?", "options": ["FTP", "SMTP", "HTTP", "SNMP"], "answer": "HTTP"},
    {"q": "Which Python collection is immutable?", "options": ["list", "set", "dictionary", "tuple"], "answer": "tuple"},
    {"q": "Which operator is used for power?", "options": ["*", "**", "//", "%"], "answer": "**"},
    {"q": "Which function prints output?", "options": ["input()", "print()", "write()", "display()"], "answer": "print()"},
    {"q": "Which company owns GitHub?", "options": ["Google", "Microsoft", "Amazon", "Meta"], "answer": "Microsoft"},
    {"q": "Which HTML tag is semantic?", "options": ["<div>", "<span>", "<header>", "<font>"], "answer": "<header>"},
    {"q": "Which keyword is used to handle exceptions?", "options": ["try", "catch", "except", "error"], "answer": "except"},
    {"q": "Which DB uses tables?", "options": ["MongoDB", "Firebase", "MySQL", "Redis"], "answer": "MySQL"},
    {"q": "Which tool is used for version control?", "options": ["Git", "Docker", "Jenkins", "Kubernetes"], "answer": "Git"},

    {"q": "Which tag is used for list item?", "options": ["<li>", "<ul>", "<ol>", "<list>"], "answer": "<li>"},
    {"q": "Which Python file extension?", "options": [".pt", ".pyt", ".py", ".python"], "answer": ".py"},
    {"q": "Which loop runs at least once?", "options": ["for", "while", "do-while", "foreach"], "answer": "do-while"},
    {"q": "Which is cloud platform?", "options": ["AWS", "Windows", "Linux", "Oracle DB"], "answer": "AWS"},
    {"q": "Which symbol for modulo?", "options": ["%", "//", "**", "/"], "answer": "%"},
    {"q": "Which CSS property sets color?", "options": ["font", "color", "background", "style"], "answer": "color"},
    {"q": "Which tag is used for form?", "options": ["<form>", "<input>", "<label>", "<button>"], "answer": "<form>"},
    {"q": "Which keyword creates class?", "options": ["define", "class", "struct", "object"], "answer": "class"},
    {"q": "Which one is frontend framework?", "options": ["Flask", "Django", "React", "Node"], "answer": "React"},
    {"q": "Which data structure uses FIFO?", "options": ["Stack", "Queue", "Tree", "Graph"], "answer": "Queue"}
]


app = Flask(__name__)
app.secret_key = "edunet_secret_key"


def db():
    return sqlite3.connect("database.db")

# @app.route("/")
# def home():
#     return render_template("home.html")

@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        con = db()
        cur = con.cursor()
        cur.execute("SELECT * FROM users WHERE email=? AND password=?", (email,password))
        user = cur.fetchone()
        con.close()

        if user:
            session["uid"] = user[0]
            return redirect("/dashboard")
    return render_template("login.html")
@app.route("/admin_login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        con = sqlite3.connect("database.db")
        cur = con.cursor()
        cur.execute(
            "SELECT id,name,email,password FROM users WHERE role='admin'"
        )
        admin = cur.fetchone()
        con.close()

        if admin and email == admin[2] and password == admin[3]:
            session["admin_id"] = admin[0]
            return redirect("/admin_dashboard")

        return "Invalid admin credentials"

    return render_template("admin_login.html")

@app.route("/signup", methods=["GET","POST"])
def signup():
    if request.method == "POST":
        con = db()
        cur = con.cursor()
        cur.execute(
            "INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)",
            (request.form["name"], request.form["email"], request.form["password"], "student")
        )
        con.commit()
        con.close()
        return redirect("/login")
    return render_template("signup.html")

@app.route("/dashboard")
def dashboard():
    return render_template("student_dashboard.html")

from flask import flash

from flask import flash, redirect, url_for

@app.route("/profile", methods=["GET", "POST"])
def profile():
    if "uid" not in session:
        return redirect("/login")

    uid = session["uid"]
    con = sqlite3.connect("database.db")
    cur = con.cursor()

    if request.method == "POST":
        roll_no = request.form["roll_no"]
        course = request.form["course"]
        branch = request.form["branch"]
        cgpa = request.form["cgpa"]
        skills = request.form["skills"]

        cur.execute("DELETE FROM student_profile WHERE user_id=?", (uid,))
        cur.execute("""
            INSERT INTO student_profile
            (user_id, roll_no, course, branch, cgpa, skills)
            VALUES (?,?,?,?,?,?)
        """, (uid, roll_no, course, branch, cgpa, skills))

        con.commit()
        con.close()
        flash("Profile updated successfully ✅")
        return redirect("/profile")

    # cur.execute("SELECT * FROM student_profile WHERE user_id=?", (uid,))
    cur.execute("""
SELECT roll_no, course, branch, cgpa, skills
FROM student_profile
WHERE user_id=?
""", (uid,))

    data = cur.fetchone()
    con.close()

    return render_template("profile.html", data=data)

@app.route("/skill_test")
def skill_test():
    if "uid" not in session:
        return redirect("/login")

    questions = random.sample(QUESTIONS, len(QUESTIONS))
    session["questions"] = questions

    return render_template("skill_test.html", questions=questions)

@app.route("/submit_test", methods=["POST"])
def submit_test():
    if "uid" not in session:
        return redirect("/login")

    questions = session.get("questions", [])
    score = 0

    for i, q in enumerate(questions):
        if request.form.get(f"q{i}") == q["answer"]:
            score += 1

    total = len(questions)
    percentage = (score / total) * 100 if total > 0 else 0
    level = "good" if percentage >= 50 else "improve"

    # ✅ STORE RESULT IN DATABASE
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    cur.execute("""
        INSERT INTO skill_results (user_id, score, total, percentage, level)
        VALUES (?, ?, ?, ?, ?)
    """, (session["uid"], score, total, percentage, level))
    con.commit()
    con.close()

    return render_template(
        "result.html",
        score=score,
        total=total,
        percentage=percentage,
        level=level
    )


# @app.route("/result", methods=["POST"])
# def result():
#     score = int(request.form["score"])
#     percentage = (score/50)*100

#     con = db()
#     cur = con.cursor()
#     cur.execute("INSERT INTO test_result VALUES(?,?,?)",
#                 (session["uid"], score, percentage))
#     con.commit()
#     con.close()

#     return render_template("result.html", percentage=percentage)
@app.route("/view_skill_results")
def view_skill_results():
    if "admin_id" not in session:
        return redirect("/admin_login")

    con = sqlite3.connect("database.db")
    cur = con.cursor()

    cur.execute("""
        SELECT users.name, users.email,
               skill_results.score,
               skill_results.total,
               skill_results.percentage,
               skill_results.level,
               skill_results.taken_at
        FROM skill_results
        JOIN users ON users.id = skill_results.user_id
        ORDER BY skill_results.taken_at DESC
    """)

    results = cur.fetchall()
    con.close()

    return render_template("view_skill_results.html", results=results)

@app.route("/recommendations")
def recommendations():
    return render_template("recommendations.html")

@app.route("/interview_prep")
def interview_prep():
    return render_template("interview_prep.html")

@app.route("/resume")
def resume():
    return render_template("resume_templates.html")
@app.route("/resume/details", methods=["GET", "POST"])
def resume_details():
    if request.method == "POST":
        return redirect("/resume")
    return render_template("resume_details.html")

@app.route("/linkedin")
def linkedin():
    return render_template("linkedin.html")

@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    if "uid" not in session:
        return redirect("/login")

    if request.method == "POST":
        rating = request.form.get("rating")
        comments = request.form.get("comments")
        uid = session["uid"]

        con = sqlite3.connect("database.db")
        cur = con.cursor()
        cur.execute(
            "INSERT INTO feedback (user_id, rating, comments) VALUES (?,?,?)",
            (uid, rating, comments)
        )
        con.commit()
        con.close()

        flash("Thank you for your feedback 😊")
        return redirect("/feedback")

    return render_template("feedback.html")

    

@app.route("/admin_dashboard")
def admin_dashboard():
    if "admin_id" not in session:
        return redirect("/admin_login")

    return render_template("admin_dashboard.html")

@app.route("/view_students")
def view_students():
    if "admin_id" not in session:
        return redirect("/admin_login")

    con = sqlite3.connect("database.db")
    cur = con.cursor()
    cur.execute(
        "SELECT id, name, email FROM users WHERE role='student'"
    )
    students = cur.fetchall()
    con.close()

    return  render_template("view_students.html", students=students)
@app.route("/view_feedback")
def view_feedback():
    if "admin_id" not in session:
        return redirect("/admin_login")

    con = sqlite3.connect("database.db")
    cur = con.cursor()

    cur.execute("""
        SELECT users.name, users.email, feedback.rating, feedback.comments
        FROM feedback
        JOIN users ON users.id = feedback.user_id
    """)

    feedbacks = cur.fetchall()
    con.close()

    return render_template("view_feedback.html", feedbacks=feedbacks)
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
   app.run(debug=True)

