from flask_wtf import FlaskForm
from wtforms import BooleanField, SelectField, StringField, SubmitField, IntegerField
from wtforms.validators import InputRequired, Length

class UserForm(FlaskForm):
    username = StringField("username", validators=[InputRequired(), Length(max=80)],)
    email = StringField("email", validators=[Length(max=128),])
    submit = SubmitField("Create User")

class TaskForm(FlaskForm):
    user_id = IntegerField("User_id")
    title = StringField("Title", validators=[InputRequired(), Length(max=120)],)
    priority = SelectField("Priority", choices=[("low", "Low"), ("medium", "Medium"),
                                                ("high", "High"),
                                                ])
    completed = BooleanField("Completed")
    submit = SubmitField("Create Task")

class DeleteForm(FlaskForm):
    submit = SubmitField("Delete Task")
