from flask_wtf import FlaskForm
from wtforms import BooleanField, SelectField, StringField, SubmitField
from wtforms.validators import InputRequired, Length

class TaskForm(FlaskForm):
    title = StringField("Title", validators=[InputRequired(), Length(max=120)],)
    priority = SelectField("Priority", choices=[("low", "Low"), ("medium", "Medium"),
                                                ("high", "High"),
                                                ])
    completed = BooleanField("Completed")
    submit = SubmitField("Create Task")

