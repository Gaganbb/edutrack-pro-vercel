
from flask import Flask, render_template, request, redirect
from database import add_student, get_students

app = Flask(__name__)

@app.route("/")
def home():
    students = get_students()
    return render_template("index.html", students=students)

@app.route("/add", methods=["POST"])
def add():
    student = {
        "name": request.form.get("name"),
        "email": request.form.get("email")
    }
    add_student(student)
    return redirect("/")

# Vercel entry
def handler(request, context):
    return app(request.environ, start_response=lambda *args: None)
