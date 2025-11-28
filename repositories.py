# src/repositories.py
from src.extensions import db
from src.models import User, Task

class UserRepository:
    @staticmethod
    def create_user(email, password_hash):
        user = User(email=email, password_hash=password_hash)
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def find_by_email(email):
        return User.query.filter_by(email=email).first()

    @staticmethod
    def find_by_id(user_id):
        return User.query.get(user_id)

class TaskRepository:
    @staticmethod
    def create_task(title, due_date, user_id):
        task = Task(title=title, due_date=due_date, user_id=user_id)
        db.session.add(task)
        db.session.commit()
        return task

    @staticmethod
    def get_user_tasks(user_id):
        return Task.query.filter_by(user_id=user_id).all()

    @staticmethod
    def find_task(task_id, user_id):
        return Task.query.filter_by(id=task_id, user_id=user_id).first()

    @staticmethod
    def update_task(task, completed=None):
        if completed is not None:
            task.completed = completed
        db.session.commit()
        return task

    @staticmethod
    def delete_task(task):
        db.session.delete(task)
        db.session.commit()