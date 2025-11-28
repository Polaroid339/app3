# src/controllers.py
from flask import request, jsonify
from flask_jwt_extended import create_access_token, get_jwt_identity
from src.extensions import bcrypt
from src.repositories import UserRepository, TaskRepository


# --- Auth Controller ---

def register():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"msg": "Preencha todos os dados"}), 400

    if UserRepository.find_by_email(email):
        return jsonify({"msg": "Email já cadastrado"}), 400

    hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
    UserRepository.create_user(email, hashed_pw)

    return jsonify({"msg": "Usuário criado com sucesso"}), 201


def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    user = UserRepository.find_by_email(email)

    if user and bcrypt.check_password_hash(user.password_hash, password):
        access_token = create_access_token(identity=str(user.id))
        return jsonify(access_token=access_token), 200

    return jsonify({"msg": "Credenciais inválidas"}), 401


# --- Task Controller ---

def get_tasks():
    user_id = get_jwt_identity()
    tasks = TaskRepository.get_user_tasks(user_id)

    output = []
    for t in tasks:
        output.append({
            'id': t.id,
            'title': t.title,
            'due_date': t.due_date,
            'completed': t.completed
        })
    return jsonify(output), 200


def create_task():
    user_id = get_jwt_identity()
    data = request.get_json()

    if not data.get('title'):
        return jsonify({"msg": "Título é obrigatório"}), 400

    TaskRepository.create_task(
        title=data.get('title'),
        due_date=data.get('due_date'),
        user_id=user_id
    )
    return jsonify({"msg": "Tarefa criada"}), 201


def update_task_status(id):
    user_id = get_jwt_identity()
    task = TaskRepository.find_task(id, user_id)

    if not task:
        return jsonify({"msg": "Tarefa não encontrada"}), 404

    data = request.get_json()
    completed = data.get('completed')

    TaskRepository.update_task(task, completed=completed)
    return jsonify({"msg": "Atualizado"}), 200


def delete_task(id):
    user_id = get_jwt_identity()
    task = TaskRepository.find_task(id, user_id)

    if not task:
        return jsonify({"msg": "Tarefa não encontrada"}), 404

    TaskRepository.delete_task(task)
    return jsonify({"msg": "Deletado"}), 200