from flask import Flask, request, jsonify
from flask_cors import CORS
from clases import FacadeMascotas, Cuidador
import pymongo

app = Flask(__name__)
CORS(app)

# Conecta a la base local
cliente = pymongo.MongoClient("mongodb://localhost:27017/")
# Selecciona base datos
db = cliente["sistema_mascotas"]
# Tabla perdidas
col_perdidas = db["perdidas"]
# Tabla cuidadores
col_cuidadores = db["cuidadores"]

@app.route('/reportar', methods=['POST'])
def reportar():
    # Obtiene los datos
    datos = request.json
    # Facade
    facade = FacadeMascotas()
    
    # Obtiene los cuidadores
    lista_db = list(col_cuidadores.find({}))
    for c in lista_db:
        # Reconstruye
        obj = Cuidador(c["nombre"], c["rol"], c["alertas"])
        facade.agregar_cuidador(obj)
    
    # nombre
    nombre = datos["nombre"]
    # especie
    especie = datos["especie"]
    # raza
    raza = datos["raza"]
    # descripcion
    descripcion = datos["descripcion"]
    # latitud
    latitud = datos["latitud"]
    # longitud
    longitud = datos["longitud"]
    
    # Valida los datos vacios
    if nombre != "":
        if especie != "":
            facade.reportar_mascota(nombre, especie, raza, descripcion, latitud, longitud)
            # Guarda en db
            col_perdidas.insert_one(datos.copy())
            # Mensaje
            return jsonify({"mensaje": "Reporte guardado y notificado"})
    
    # Error
    return jsonify({"mensaje": "Error en los datos"})

@app.route('/cuidador', methods=['POST'])
def cuidador():
    # Obtiene los datos
    datos = request.json
    nombre = datos["nombre"]
    
    # Valida los datos vacios
    if nombre != "":
        # Guarda en db
        col_cuidadores.insert_one(datos.copy())
        # Mensaje
        return jsonify({"mensaje": "Cuidador guardado correctamente"})
    
    # Error
    return jsonify({"mensaje": "Error en los datos"})

@app.route('/datos', methods=['GET'])
def ver_datos():
    # Obtiene lista de nascotas perdidas
    perdidas = list(col_perdidas.find({}, {"_id": 0}))
    # Obtiene lista de cuidadores
    cuidadores = list(col_cuidadores.find({}, {"_id": 0}))
    
    # Diccionario final
    resultado = {
        "reportes_perdidas": perdidas,
        "lista_cuidadores": cuidadores
    }
    # Formato json
    return jsonify(resultado)

if __name__ == '__main__':
    app.run(port=5000)