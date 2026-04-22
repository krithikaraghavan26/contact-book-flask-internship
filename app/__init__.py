from flask import Flask
from app.db import init_db
from app.auth.routes import auth_bp
from app.contacts.routes import contacts_bp
from app.main.routes import main_bp
from app.errors import register_errors

def create_app():
    app = Flask(__name__)
    app.secret_key = "intern-secret-key"

    init_db()

    app.register_blueprint(auth_bp)
    app.register_blueprint(contacts_bp)
    app.register_blueprint(main_bp)

    register_errors(app)

    return app