from flask import Blueprint, request, jsonify
import bcrypt
from flask_jwt_extended import create_access_token
from app.models.usuario import Usuario

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods = ['POST'])

def login():
    data = request.get_json()

    usuario = Usuario.query.filter_by(username = data['username']).first()

    if usuario is None:
        return jsonify({'error': 'Usuario no encontrado'}), 404
    
    password_correcta = bcrypt.checkpw(
        data['password'].encode('utf-8'),
        usuario.password.encode('utf-8')
    )

    if not password_correcta:
        return jsonify({"error": "El password es incorrecto"}), 401
    
    token = create_access_token(identity=str(usuario.id))
    return jsonify({'token': token}), 200
