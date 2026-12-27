
import os
import mysql.connector
from mysql.connector import Error

from flask import Flask, request, jsonify
from flask_cors import CORS


app = Flask(__name__)

CORS(app)


# ==========================================
# CONFIGURACIÓN MYSQL
# ==========================================

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "patricio",
    "database": "jorge_db",
    "port": 3306
}


# ==========================================
# CONEXIÓN A MYSQL
# ==========================================

def conectar_db():
    return mysql.connector.connect(**DB_CONFIG)


# ==========================================
# CREAR TABLA
# ==========================================

def crear_tabla():

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(150) NOT NULL,
            descripcion TEXT NOT NULL,
            precio DECIMAL(10,2) NOT NULL,
            categoria VARCHAR(100) NOT NULL
        )
    """)

    conexion.commit()

    cursor.close()
    conexion.close()


crear_tabla()


# ==========================================
# RUTA PRINCIPAL
# ==========================================

@app.route("/")
def inicio():

    return jsonify({
        "mensaje": "API CRUD conectada a MySQL correctamente"
    })


# ==========================================
# GET - LISTAR PRODUCTOS
# ==========================================

@app.route("/productos", methods=["GET"])
def obtener_productos():

    conexion = conectar_db()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM productos ORDER BY id DESC"
    )

    productos = cursor.fetchall()

    cursor.close()
    conexion.close()

    return jsonify(productos)


# ==========================================
# GET - OBTENER UN PRODUCTO
# ==========================================

@app.route("/productos/<int:id>", methods=["GET"])
def obtener_producto(id):

    conexion = conectar_db()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM productos WHERE id = %s",
        (id,)
    )

    producto = cursor.fetchone()

    cursor.close()
    conexion.close()

    if producto is None:
        return jsonify({
            "error": "Producto no encontrado"
        }), 404

    return jsonify(producto)


# ==========================================
# POST - CREAR PRODUCTO
# ==========================================

@app.route("/productos", methods=["POST"])
def crear_producto():

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "error": "No se enviaron datos válidos"
        }), 400

    nombre = datos.get("nombre")
    descripcion = datos.get("descripcion")
    precio = datos.get("precio")
    categoria = datos.get("categoria")

    if not all([
        isinstance(nombre, str) and nombre.strip(),
        isinstance(descripcion, str) and descripcion.strip(),
        precio is not None,
        isinstance(categoria, str) and categoria.strip()
    ]):
        return jsonify({
            "error": "Todos los campos son obligatorios"
        }), 400

    try:
        precio = float(precio)

        if precio < 0:
            raise ValueError()

    except (ValueError, TypeError):
        return jsonify({
            "error": "El precio debe ser un número válido y positivo"
        }), 400

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO productos
        (nombre, descripcion, precio, categoria)
        VALUES (%s, %s, %s, %s)
    """, (
        nombre.strip(),
        descripcion.strip(),
        precio,
        categoria.strip()
    ))

    conexion.commit()

    nuevo_id = cursor.lastrowid

    cursor.close()
    conexion.close()

    return jsonify({
        "mensaje": "Producto creado correctamente",
        "id": nuevo_id
    }), 201


# ==========================================
# PUT - ACTUALIZAR PRODUCTO
# ==========================================

@app.route("/productos/<int:id>", methods=["PUT"])
def actualizar_producto(id):

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "error": "No se enviaron datos válidos"
        }), 400

    nombre = datos.get("nombre")
    descripcion = datos.get("descripcion")
    precio = datos.get("precio")
    categoria = datos.get("categoria")

    if not all([
        isinstance(nombre, str) and nombre.strip(),
        isinstance(descripcion, str) and descripcion.strip(),
        precio is not None,
        isinstance(categoria, str) and categoria.strip()
    ]):
        return jsonify({
            "error": "Todos los campos son obligatorios"
        }), 400

    try:
        precio = float(precio)

        if precio < 0:
            raise ValueError()

    except (ValueError, TypeError):
        return jsonify({
            "error": "Precio inválido"
        }), 400

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT id FROM productos WHERE id = %s",
        (id,)
    )

    if cursor.fetchone() is None:

        cursor.close()
        conexion.close()

        return jsonify({
            "error": "Producto no encontrado"
        }), 404

    cursor.execute("""
        UPDATE productos
        SET nombre = %s,
            descripcion = %s,
            precio = %s,
            categoria = %s
        WHERE id = %s
    """, (
        nombre.strip(),
        descripcion.strip(),
        precio,
        categoria.strip(),
        id
    ))

    conexion.commit()

    cursor.close()
    conexion.close()

    return jsonify({
        "mensaje": "Producto actualizado correctamente"
    })


# ==========================================
# DELETE - ELIMINAR PRODUCTO
# ==========================================

@app.route("/productos/<int:id>", methods=["DELETE"])
def eliminar_producto(id):

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM productos WHERE id = %s",
        (id,)
    )

    eliminado = cursor.rowcount > 0

    conexion.commit()

    cursor.close()
    conexion.close()

    if not eliminado:
        return jsonify({
            "error": "Producto no encontrado"
        }), 404

    return jsonify({
        "mensaje": "Producto eliminado correctamente"
    })


# ==========================================
# EJECUTAR SERVIDOR
# ==========================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=True
    )
