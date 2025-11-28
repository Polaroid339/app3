# src/routes.py
from flask import Blueprint, send_from_directory
from flask_jwt_extended import jwt_required
import os

# Importando os controllers (as funções lógicas)
from src.controllers import register, login, get_tasks, create_task, update_task_status, delete_task

# Criando agrupamentos de rotas (Blueprints)
api_bp = Blueprint('api', __name__, url_prefix='/api')
main_bp = Blueprint('main', __name__)

# --- ROTAS DA API ---
api_bp.route('/register', methods=['POST'])(register)
api_bp.route('/login', methods=['POST'])(login)

# Rotas protegidas (exigem Token)
api_bp.route('/tasks', methods=['GET'])(jwt_required()(get_tasks))
api_bp.route('/tasks', methods=['POST'])(jwt_required()(create_task))
api_bp.route('/tasks/<int:id>', methods=['PUT'])(jwt_required()(update_task_status))
api_bp.route('/tasks/<int:id>', methods=['DELETE'])(jwt_required()(delete_task))

# --- ROTA DO FRONTEND (SPA) ---
# Isso serve o index.html que está na raiz do projeto (fora de /src)
@main_bp.route('/', defaults={'path': ''})
@main_bp.route('/<path:path>')
def serve_frontend(path):
    # '..' significa: volte uma pasta (saia de src/) e pegue index.html na raiz
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    return send_from_directory(root_dir, 'index.html')