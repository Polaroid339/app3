# src/__init__.py
from flask import Flask
from dotenv import load_dotenv
import os

from src.extensions import db, bcrypt, jwt
from src.routes import api_bp, main_bp

# Carrega variáveis do arquivo .env
load_dotenv()

def create_app():
    app = Flask(__name__)

    # Configurações vindas do .env ou padrão
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///tasks.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'fallback_secret')

    # Inicializa as extensões
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)

    # Registra as Rotas (Blueprints)
    app.register_blueprint(api_bp)
    app.register_blueprint(main_bp)

    # Cria o banco de dados (se não existir)
    with app.app_context():
        # Importa os models aqui para o SQLAlchemy reconhecê-los antes de criar
        from src import models
        db.create_all()

    return app