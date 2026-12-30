from flask import Blueprint, render_template, abort, url_for, flash, redirect


main = Blueprint("main", __name__)

@main.route('/')
def index():
    return render_template("base.html")

@main.route('/home')
def home():
    return render_template("home.html")

@main.route('/dashboard')
def dashboard():
    tasks = [
            {"title": "move isa", "done" : False},
            {"title": "b/f at Taste cafe", "done": True},
            {"title": "sort mortgage", "done": False}
            ]
    return render_template("dashboard.html", tasks=tasks)

@main.route('/user/<username>')
def user(username):
    flash("user saved successfully")
    return render_template("user.html", username=username)

@main.route('/task/<int:task_id>', methods=["GET", "POST"])
def task_api(task_id):
    if task_id == 0:
        flash("Invalid task-id, redirecting back to home")
        return redirect(url_for('main.home'))
    return render_template("dashboard.html")

