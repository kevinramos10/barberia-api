from app.database import db

class Barbero(db.Model):
    __tablename__ = 'barberos'

    id = db.Column(db.Integer, primary_key = True)
    nombres = db.Column(db.String(50), nullable = False)
    apellidos = db.Column(db.String(50), nullable = False)