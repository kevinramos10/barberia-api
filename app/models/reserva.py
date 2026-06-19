from app.database import db
from app.models.barbero import Barbero
from app.models.cliente import Cliente
from app.models.horario import HorarioDisponible

class Reserva(db.Model):
    __tablename__ = 'reservas'

    id = db.Column(db.Integer, primary_key = True)
    fecha = db.Column(db.Date, nullable = False)
    barbero_id = db.Column(db.Integer, db.ForeignKey('barberos.id'), nullable = False) 
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'),nullable = False)
    horario_id = db.Column(db.Integer, db.ForeignKey('horarios_disponibles.id'), nullable = False)

    barbero = db.relationship('Barbero', backref = 'reservas')
    cliente = db.relationship('Cliente', backref = 'reservas')
    horario = db.relationship('HorarioDisponible', backref = 'reservas')