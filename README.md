# ✂️ Barber Shop — Backend API

API REST desarrollada con Flask y Python para gestionar las reservas de una barbería. Incluye autenticación JWT, validaciones y conexión a SQL Server.

## 🛠️ Tecnologías utilizadas

- Python 3.13
- Flask
- SQLAlchemy
- Flask-Migrate
- Flask-JWT-Extended
- Bcrypt
- SQL Server
- Pyodbc

## 🗄️ Base de datos

### Tablas

| Tabla | Descripción |
|-------|-------------|
| `barberos` | Información de los barberos |
| `clientes` | Información de los clientes |
| `horarios_disponibles` | Slots de horarios disponibles |
| `reservas` | Reservas realizadas |
| `usuarios` | Usuarios administradores |

## 🔗 Endpoints

### 🔐 Autenticación
| Método | URL | Descripción |
|--------|-----|-------------|
| POST | `/login` | Login de administrador, devuelve token JWT |

### 💈 Barberos
| Método | URL | Descripción |
|--------|-----|-------------|
| GET | `/barberos` | Listar todos los barberos |
| POST | `/barberos` | Crear un barbero |
| GET | `/barberos/<id>` | Obtener barbero por ID |
| DELETE | `/barberos/<id>` | Eliminar barbero |

### 👤 Clientes
| Método | URL | Descripción |
|--------|-----|-------------|
| GET | `/clientes` | Listar todos los clientes |

### 🕐 Horarios
| Método | URL | Descripción |
|--------|-----|-------------|
| GET | `/horarios` | Listar todos los horarios disponibles |

### 📅 Reservas
| Método | URL | Descripción |
|--------|-----|-------------|
| GET | `/reservas` | Listar todas las reservas |
| POST | `/reservas` | Crear reserva y cliente |
| GET | `/reservas/hoy` | Reservas del día de hoy |
| GET | `/reservas/hoy/total` | Total de reservas de hoy |
| GET | `/reservas/hoy/barbero/<id>` | Total de reservas de hoy por barbero |
| GET | `/reservas/filtrar` | Filtrar reservas por fecha y/o barbero |
| GET | `/reservas/barbero/<id>` | Reservas por barbero con rango de fechas |

## ✨ Funcionalidades

- CRUD de barberos y reservas
- Creación automática de cliente al reservar
- Validación de campos obligatorios
- Validación de formato y longitud de DNI y celular
- Validación de fecha no pasada
- Validación de horario no pasado si la fecha es hoy
- Validación de disponibilidad de horario por barbero
- Si el cliente ya existe por DNI solo crea la reserva
- Autenticación con JWT
- Contraseñas encriptadas con Bcrypt
- Horarios predefinidos cargados automáticamente
- Variables de entorno con python-dotenv
- Migraciones con Flask-Migrate

## ⚙️ Instalación

1. Clona el repositorio
```bash
git clone https://github.com/kevinramos10/barberia-api.git
cd barberia-api
```

2. Crea y activa el entorno virtual
```bash
python -m venv venv
venv\Scripts\activate
```

3. Instala las dependencias
```bash
pip install -r requirements.txt
```

4. Crea tu archivo `.env` basándote en `.env.example`
SECRET_KEY=tu_clave_aqui

JWT_SECRET_KEY=tu_jwt_clave_aqui

DB_SERVER=localhost\SQLEXPRESS

DB_NAME=barberia_db

DB_USER=tu_usuario

DB_PASSWORD=tu_password

5. Crea la base de datos en SQL Server
```sql
CREATE DATABASE barberia_db
```

6. Ejecuta las migraciones
```bash
flask db upgrade
```

7. Corre el servidor
```bash
python run.py
```

## 🔗 Repositorio Frontend

👉 [barberia-web](https://github.com/kevinramos10/barberia-web)