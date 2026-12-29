from flask import Blueprint

main = Blueprint("main", __name__)

@main.route('/')
def home():
    return f"<h1>Welcome to todoapp</h1>"

@main.route('/about')
def about():
    return "<p>A database-driven flask project.</p>"

@main.route('/user/<username>')
def user(username):
    return f"<h1>Welcome to {username}</h1>"
