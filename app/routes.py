from flask import Blueprint, render_template, abort, url_for, flash, redirect,request
from app.forms import TaskForm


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

@main.route('tasks/new', methods=["GET", "POST"])
def create_task():
    form = TaskForm()
    if form.validate_on_submit():
        flash(f"Task {form.title.data} added to To-Do list")
        return redirect(url_for('main.dashboard'))
    return render_template('create.html', form=form)

    
