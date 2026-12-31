from flask_sqlalchemy import SQLAlchemy
import sqlalchemy.orm as so
import sqlalchemy as sa
from datetime import datetime, timezone
from app.extensions import db

class User(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(80), unique=True)
    email: so.Mapped[str] = so.mapped_column(sa.String(255), unique=True)
    tasks: so.Mapped[list["Task"]] = so.relationship(back_populates="user")

class Task(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    title: so.Mapped[str] = so.mapped_column(sa.String(128))
    priority: so.Mapped[str] = so.mapped_column(sa.String(32), default="Low")
    completed: so.Mapped[bool] = so.mapped_column(default=False)
    created_at: so.Mapped[datetime] = so.mapped_column(default=lambda: datetime.now(timezone.utc))
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey("user.id"), nullable=False)
    user: so.Mapped["User"] = so.relationship(back_populates="tasks")

    def convertPriorityToString(priority):
        if priority == 1:
            priority_str = "Low"
        elif priority == 2:
            priority_str = "Medium"
        elif priority == 3:
            priority_str = "High"
        else:
            priority_str = "Invalid"
        return priority_str

    def convertStringToPriority(priority_str):
        if priority_str == "Low":
            priority = 1
        elif priority_str == "Medium":
            priority = 2
        elif priority_str == "High":
            priority = 3
        else:
            priority = 0
        return priority
