from flask import Blueprint, request, jsonify
from app.database import db
from app.models.horario import HorarioDisponible

horarios_bp = Blueprint('horarios', __name__)

#GET - Listar todos los horarios
@horarios_bp.route('/horarios', methods = ['GET'])

def get_horarios():
    horarios = HorarioDisponible.query.all()
    resultado = []

    for horario in horarios:
        resultado.append({
            'id': horario.id,
            'hora_inicio': horario.hora_inicio.strftime('%H:%M'),
            'hora_fin': horario.hora_fin.strftime('%H:%M')
        })
    return jsonify(resultado)