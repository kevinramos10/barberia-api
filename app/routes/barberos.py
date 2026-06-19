from flask import Blueprint, request, jsonify
from app.database import db
from app.models.barbero import Barbero

barberos_bp = Blueprint('barberos', __name__)

#GET - Listar todos Los Barberos
@barberos_bp.route('/barberos', methods = ['GET'])

def get_barberos():
    barberos = Barbero.query.all()
    resultado = []
    for barbero in barberos:
        resultado.append({
            'id': barbero.id,
            'nombres': barbero.nombres,
            'apellidos': barbero.apellidos
        })
    return jsonify(resultado)


#POST - Crear barbero
@barberos_bp.route('/barberos', methods = ['POST'])

def crear_barbero():
    
    data = request.get_json()

    nuevo_barbero = Barbero(
        nombres = data['nombres'],
        apellidos = data['apellidos']
    )

    db.session.add(nuevo_barbero)
    db.session.commit()

    return jsonify({'mensaje': 'Barbero creado correctamente'}), 201

