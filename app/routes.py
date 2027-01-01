from flask import Blueprint, render_template, abort, url_for, flash, redirect,request
from app.forms import TaskForm, UserForm
from app.models import Task, User
from app.extensions import db


main = Blueprint("main", __name__)

@main.route('/')
def index():
    return render_template("base.html")

@main.route('/home')
def home():
    return render_template("home.html")

@main.route('/dashboard')
def dashboard():
#    stmt = db.select(Task)
#    result = db.session.execute(stmt)
#    tasks = result.scalars().all()
    stmt = db.select(User)
    result = db.session.execute(stmt)
    users = result.scalars().all()
    return render_template("dashboard.html", users=users)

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

@main.route('/tasks/new', methods=["GET", "POST"])
def create_task():
    form = TaskForm()
    if form.validate_on_submit():
        task = Task()
        task.user_id = form.user_id()
        task.title = form.title.data
        task.priority = form.priority.data
        task.completed = form.completed()
        flash(f"Task {form.title.data} added to To-Do list")
        return redirect(url_for('main.dashboard'))
    return render_template('create.html', form=form)

    
@main.route('/users/<int:user_id>/tasks/new', methods=["GET", "POST"])
def new_task(user_id):
    owner=db.get_or_404(User, user_id)
    form = TaskForm()
    if form.validate_on_submit():
        task = Task(title=form.title.data.strip(), priority=form.priority.data, 
                    completed=form.completed.data,
                    user=owner)
        try:
            db.session.add(task)
            db.session.commit()
            flash(f"Task {form.title.data} added to To-Do list")
        except Exception:
            db.session.rollback()
            raise
        return redirect(url_for('main.dashboard'))
    return render_template('create.html', form=form)

@main.route('/users/add', methods=["GET", "POST"])
def add_user():
    form = UserForm()
    if form.validate_on_submit():
        user = User(username=form.username.data.strip(), email=form.email.data)
        try:
            db.session.add(user)
            db.session.commit()
            flash(f"User {user.username}, {user.id} added")
        except Exception:
            db.session.rollback()
            raise
        return redirect(url_for('main.dashboard'))
    return render_template('user.html', form=form)

@main.route('/tasks/add', methods=["GET", "POST"])
def add_task():
    form = TaskForm()
    if form.validate_on_submit():
        print(f"user_id = {form.user_id.data}")
        owner=db.get_or_404(User, form.user_id.data)
        task = Task(title=form.title.data.strip(), priority=form.priority.data, 
                    completed=form.completed.data,
                    user=owner)
        try:
            db.session.add(task)
            db.session.commit()
            flash(f"Task {form.title.data} added to To-Do list")
        except Exception:
            db.session.rollback()
            raise
        return redirect(url_for('main.dashboard'))
    return render_template('create.html', form=form)
