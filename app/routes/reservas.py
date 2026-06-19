from flask import Blueprint, request, jsonify
from app.database import db
from app.models.reserva import Reserva
from app.models.cliente import Cliente
from app.models.horario import HorarioDisponible
from datetime import date, datetime
from flask_jwt_extended import jwt_required


reserva_bp = Blueprint('reservas', __name__)

#GET - Listar todos las reservas
@reserva_bp.route('/reservas', methods = ['GET'])

def get_reservas():
    reservas = Reserva.query.all()
    resultado = []

    for reserva in reservas:
        resultado.append({
            'id': reserva.id,
            'fecha': reserva.fecha.strftime('%d-%m-%Y'),
            'barbero': f"{reserva.barbero.nombres} - {reserva.barbero.apellidos}",
            'cliente': f"{reserva.cliente.nombres} - {reserva.cliente.apellidos}",
            'telefono': reserva.cliente.celular,
            'horario': f"{reserva.horario.hora_inicio.strftime('%H:%M')} - {reserva.horario.hora_fin.strftime('%H:%M')}"
        })
    return jsonify(resultado)

#POST - Crear una Reserva y a la vez el Cliente
@reserva_bp.route('/reservas', methods = ['POST'])

def crear_reserva():

    data = request.get_json()

    if not data.get('dni'):
        return jsonify({'error': 'El dni es obligatorio!'}), 400
    if len(data['dni']) != 8:
        return jsonify({'error': 'El dni debe tener 8 digitos'}), 400
    if not data.get('nombres'):
        return jsonify({'error': 'El nombre es obligatorio!'}), 400
    if not data.get('apellidos'):
        return jsonify({'error': 'El apellido es obligatorio!'}), 400
    if not data.get('celular'):
        return jsonify({'error': 'El celular es obligatorio!'}), 400
    if len(str(data['celular'])) != 9:
        return jsonify({'error': 'El celular debe tener 9 digitos'}), 400
    if not data.get('fecha'):
        return jsonify({'error': 'La fecha es obligatorio!'}), 400
    try:
        fecha_valida = date.fromisoformat(data['fecha'])
    except ValueError:
        return jsonify({'error': 'El formato de fecha debe ser YYYY-MM-DD'}), 400
    if fecha_valida < date.today():
        return jsonify({'error': 'No puedes reservas una fecha pasada'}), 400
    if not data.get('barbero_id'):
        return jsonify({'error': 'El barbero es obligatorio!'}), 400
    if not data.get('horario_id'):
        return jsonify({'error': 'El horario es obligatorio!'}), 400

    #Hora valida que no sea atrasada
    if fecha_valida == date.today():
        hora_actual = datetime.now().time()

        #Buscamos el horario que ingreso el usuario
        horario = HorarioDisponible.query.filter_by(id = data['horario_id']).first()

        if horario.hora_inicio <= hora_actual:
            return jsonify({'error': 'Ese horario ya pasó, elige uno disponible'}), 400


    reserva_existente = Reserva.query.filter_by(
        barbero_id = data['barbero_id'],
        fecha = fecha_valida,
        horario_id = data['horario_id']
    ).first()

    if reserva_existente:
        return jsonify({'error': 'Ese horario ya está ocupado para ese barbero'}), 400

    
    cliente_existente = Cliente.query.filter_by(dni=data['dni']).first()

    if cliente_existente:
        nueva_reserva = Reserva(
        fecha = data['fecha'],
        barbero_id = data['barbero_id'],
        cliente_id = cliente_existente.id,
        horario_id = data['horario_id']
        )
        db.session.add(nueva_reserva)
        db.session.commit()
    else:
        nuevo_cliente = Cliente(
        dni = data['dni'],
        nombres = data['nombres'],
        apellidos = data['apellidos'],
        celular = data['celular']
        )
        db.session.add(nuevo_cliente)
        db.session.commit()

        nueva_reserva = Reserva(
        fecha = data['fecha'],
        barbero_id = data['barbero_id'],
        cliente_id = nuevo_cliente.id,
        horario_id = data['horario_id']
        )
        db.session.add(nueva_reserva)
        db.session.commit()

    return jsonify({'mensaje': 'Reserva creada existosamente'}), 201


#GET - Mostrar las reservas de cierta fecha
@reserva_bp.route('/reservas/barbero/<int:barbero_id>', methods=['GET'])
@jwt_required()
def reseva_barbero_fecha(barbero_id):
    fecha_inicio = request.args.get('fecha_inicio')
    fecha_fin = request.args.get('fecha_fin')

    if fecha_fin is None:
        fecha_ini = date.fromisoformat(fecha_inicio)
        reservas = Reserva.query.filter_by(barbero_id = barbero_id, fecha = fecha_ini).all()

    else:
        fecha_ini = date.fromisoformat(fecha_inicio)
        fecha_fi = date.fromisoformat(fecha_fin)
        #Filtramos reservas segun los baberos y fecha 
        reservas = Reserva.query.filter(
            Reserva.barbero_id == barbero_id,
            Reserva.fecha.between(fecha_ini, fecha_fi)
        ).all()

    # 3. Armar el resultado
    resultado = []
    for reserva in reservas:
        resultado.append({
            'id': reserva.id,
            'fecha': reserva.fecha.strftime('%d-%m-%Y'),
            'cliente': f"{reserva.cliente.nombres} {reserva.cliente.apellidos}",
            'dni': reserva.cliente.dni,
            'telefono': reserva.cliente.celular,
            'horario': f"{reserva.horario.hora_inicio.strftime('%H:%M')} - {reserva.horario.hora_fin.strftime('%H:%M')}"
        })
    # 4. Retornar
    return jsonify(resultado)                        


#GET - Mostrar el total de reservas de hoy
@reserva_bp.route('/reservas/hoy/total', methods = ['GET'])

def totalReservas():
    hoy = date.today()
    cantReservas = Reserva.query.filter_by(fecha = hoy).count()

    return jsonify(cantReservas)


#GET - Mostrar el total de reservas de hoy del barbero
@reserva_bp.route('/reservas/hoy/barbero/<int:barbero_id>', methods = ['GET'])

def totalReservasBarbero(barbero_id):
    hoy = date.today()
    cantReserBar = Reserva.query.filter(
        Reserva.barbero_id == barbero_id,
        Reserva.fecha == hoy
    ).count()

    return jsonify(cantReserBar)

#GET - Mostrar todas las reservas de hoy de todos los barberos
@reserva_bp.route('/reservas/hoy', methods = ['GET'])

def reservas_hoy():
    hoy = date.today()
    cantReserhoy = Reserva.query.filter(
        Reserva.fecha ==hoy
    ).all()

    resultado = []
    
    for reserva in cantReserhoy:
        resultado.append({
            'dni': reserva.cliente.dni,
            'nombres': reserva.cliente.nombres,
            'apellidos': reserva.cliente.apellidos,
            'celular': reserva.cliente.celular,
            'barbero': f"{reserva.barbero.nombres} - {reserva.barbero.apellidos}",
            'horario': f"{reserva.horario.hora_inicio.strftime('%H:%M')} - {reserva.horario.hora_fin.strftime('%H:%M')}",
            'fecha': f"{reserva.fecha.strftime('%d-%m-%Y')}"
        })
    return jsonify(resultado)


#GET - Mostrar segun lo que piden filtros
@reserva_bp.route('/reservas/filtrar', methods = ['GET'])

def filtrar_reservas():
    desde = request.args.get('desde')
    hasta = request.args.get('hasta')
    barbero_id = request.args.get('barbero_id')

    #Si no vienen parametros filtramos las reservas de hoy
    if not desde and not hasta and not barbero_id:
        hoy = date.today()
        reservas = Reserva.query.filter_by(fecha = hoy).all()
    else:
        consulta = Reserva.query

        if desde:
            consulta = consulta.filter(Reserva.fecha >= date.fromisoformat(desde))
        if hasta:
            consulta = consulta.filter(Reserva.fecha <= date.fromisoformat(hasta))
        if barbero_id:
            consulta = consulta.filter(Reserva.barbero_id == int(barbero_id))
        
        reservas = consulta.all()

    resultado = []

    for reserva in reservas:
        resultado.append({
            'dni': reserva.cliente.dni,
            'nombres': reserva.cliente.nombres,
            'apellidos': reserva.cliente.apellidos,
            'celular': reserva.cliente.celular,
            'barbero': f"{reserva.barbero.nombres} - {reserva.barbero.apellidos}",
            'horario': f"{reserva.horario.hora_inicio.strftime('%H:%M')} - {reserva.horario.hora_fin.strftime('%H:%M')}",
            'fecha': f"{reserva.fecha.strftime('%d-%m-%Y')}"
        })
    return jsonify(resultado)