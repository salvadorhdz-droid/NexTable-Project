from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# --- RUTAS DE NAVEGACIÓN ---

@app.route('/')
def index():
    # Renderiza la página principal de reservas
    return render_template('index.html')

@app.route('/login')
def login():
    # Renderiza la página de inicio de sesión
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    # Renderiza el panel de control general
    return render_template('dasboard.html')

@app.route('/admin')
def admin_panel():
    # Renderiza el panel de administración de empleados y restaurantes
    return render_template('admins.html')

# --- RUTAS API (Para manipulación del DOM) ---

@app.route('/api/reservas', methods=['POST'])
def crear_reserva():
    # Aquí recibirías los datos del formulario de index.html
    datos = request.json
    print(f"Nueva reserva recibida: {datos}")
    return jsonify({"status": "success", "message": "Reserva guardada correctamente"})

@app.route('/api/empleados/<int:id>', methods=['DELETE'])
def eliminar_empleado(id):
    # Lógica para eliminar un empleado del sistema
    print(f"Eliminando empleado con ID: {id}")
    return jsonify({"status": "success", "message": f"Empleado {id} eliminado"})

# --- Rutas de API para ejercicios de DOM ---
@app.route('/api/restaurantes', methods=['GET'])
def get_restaurantes():
    # Datos de ejemplo que el DOM recibirá y renderizará
    restaurantes = [
        {"id": 1, "nombre": "Mariscos La Costa", "tipo": "Pescados"},
        {"id": 2, "nombre": "Pizzería Acapulco", "tipo": "Italiana"}
    ]
    return jsonify(restaurantes)

if __name__ == '__main__':
    app.run(debug=True)