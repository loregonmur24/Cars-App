from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

def get_db():
    conn = sqlite3.connect('carros.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def inicio():
    return jsonify({"mensaje": "API de Marcas de Carros"})

@app.route('/marcas', methods=['GET'])
def obtener_marcas():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM marcas")
    marcas = cursor.fetchall()
    conn.close()
    return jsonify([dict(marca) for marca in marcas])

@app.route('/marcas', methods=['POST'])
def agregar_marca():
    datos = request.get_json()
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO marcas (nombre, pais, año_fundacion, es_lujo)
        VALUES (?, ?, ?, ?)
    ''', (datos['nombre'], datos['pais'], datos['año_fundacion'], datos['es_lujo']))
    
    conn.commit()
    nuevo_id = cursor.lastrowid
    conn.close()
    
    return jsonify({
        "mensaje": "Marca agregada",
        "id": nuevo_id
    }), 201

@app.route('/marcas/<int:id>', methods=['DELETE'])
def eliminar_marca(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM marcas WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    
    return jsonify({"mensaje": "Marca eliminada"})

if __name__ == '__main__':
    conn = sqlite3.connect('carros.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS marcas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            pais TEXT,
            año_fundacion INTEGER,
            es_lujo BOOLEAN
        )
    ''')
    
    # Datos de ejemplo
    cursor.execute("SELECT COUNT(*) FROM marcas")
    if cursor.fetchone()[0] == 0:
        marcas = [
            ('Toyota', 'Japón', 1937, False),
            ('Mercedes-Benz', 'Alemania', 1926, True),
            ('Ford', 'USA', 1903, False),
            ('Ferrari', 'Italia', 1939, True),
            ('Tesla', 'USA', 2003, True)
        ]
        cursor.executemany("INSERT INTO marcas VALUES (NULL, ?, ?, ?, ?)", marcas)
    
    conn.commit()
    conn.close()
    
    print("🚗 API corriendo en http://localhost:5000")
    app.run(debug=True, port=5000)