from app.database import db

class HorarioDisponible(db.Model):
    __tablename__ = 'horarios_disponibles'

    id = db.Column(db.Integer, primary_key = True)
    hora_inicio = db.Column(db.Time, nullable = False)
    hora_fin = db.Column(db.Time, nullable = False)