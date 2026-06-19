from flask import Flask
from flask_cors import CORS
from flask_migrate import Migrate
from app.database import db
from config import Config
from flask_jwt_extended import JWTManager

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    CORS(app)
    Migrate(app,db)
    JWTManager(app)

    with app.app_context():
        from app.models import Barbero, Cliente, HorarioDisponible, Reserva, Usuario
    
    from app.routes import barberos_bp
    app.register_blueprint(barberos_bp)

    from app.routes import clientes_bp
    app.register_blueprint(clientes_bp)

    from app.routes import horarios_bp
    app.register_blueprint(horarios_bp)

    from app.routes import reserva_bp
    app.register_blueprint(reserva_bp)

    from app.routes import auth_bp
    app.register_blueprint(auth_bp)


    return app
