from flask import Blueprint, request, jsonify
from app.models.cliente import Cliente
from app.database import db

clientes_bp = Blueprint('clientes', __name__)

#GET Listar todos los Clientes
@clientes_bp.route('/clientes', methods = ['GET'])

def get_clientes():
    clientes = Cliente.query.all()
    resultado = []

    for cliente in clientes:
        resultado.append({
            'id': cliente.id,
            'dni': cliente.dni,
            'nombres': cliente.nombres,
            'apellidos': cliente.apellidos,
            'celular': cliente.celular
        })
    return jsonify(resultado)

