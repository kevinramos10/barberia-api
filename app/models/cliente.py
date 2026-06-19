from app.database import db

class Cliente(db.Model):
    __tablename__ = 'clientes'

    id = db.Column(db.Integer, primary_key = True)
    dni = db.Column(db.String(8), nullable = False, unique=True)
    nombres = db.Column(db.String(50), nullable = False)
    apellidos = db.Column(db.String(50), nullable = False)
    celular = db.Column(db.String(9), nullable = False)
