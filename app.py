import os
import re
from flask import Flask, flash, redirect, render_template, request, url_for
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from bson.objectid import ObjectId

app = Flask(__name__)
app.secret_key = "clave_segura_proyecto_control_estudiantes"

# ========== CONEXIÓN DIRECTA A MONGODB ==========
MONGODB_URI = "mongodb+srv://yare:2510@yarsole.kfsfivn.mongodb.net/?appName=Yarsole"
MONGODB_DB = "control_estudiantes"

print(f"🔍 Conectando a MongoDB...")

try:
    client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
    db = client[MONGODB_DB]
    estudiantes_col = db["estudiantes"]
    estudiantes_col.create_index("matricula", unique=True)
    print("✅ Conexión exitosa a MongoDB Atlas")
except Exception as e:
    print(f"❌ Error de conexión: {e}")
    client = None
    db = None
    estudiantes_col = None

def correo_valido(correo):
    patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(patron, correo) is not None

# ========== RUTAS ==========

@app.route("/")
def inicio():
    if estudiantes_col is None:
        return "Error: No hay conexión a la base de datos", 500
    
    buscar_matricula = request.args.get("buscar_matricula", "")
    buscar_nombre = request.args.get("buscar_nombre", "")
    filtrar_grupo = request.args.get("filtrar_grupo", "")
    ordenar = request.args.get("ordenar", "")
    
    query = {}
    if buscar_matricula:
        query["matricula"] = {"$regex": buscar_matricula, "$options": "i"}
    if buscar_nombre:
        query["nombre"] = {"$regex": buscar_nombre, "$options": "i"}
    if filtrar_grupo:
        query["grupo"] = filtrar_grupo
    

    sort_field = None
    if ordenar == "semestre":
        sort_field = ("semestre", 1)  # 1 = ascendente
    
    if sort_field:
        estudiantes = list(estudiantes_col.find(query).sort(sort_field[0], sort_field[1]))
    else:
        estudiantes = list(estudiantes_col.find(query))
    
    total = estudiantes_col.count_documents({})
    
    return render_template("index.html", estudiantes=estudiantes, total=total)

@app.route("/agregar", methods=["GET", "POST"])
def agregar_estudiante():
    if estudiantes_col is None:
        return "Error: No hay conexión a la base de datos", 500
    
    if request.method == "POST":
        matricula = request.form.get("matricula")
        nombre = request.form.get("nombre")
        apellido_paterno = request.form.get("apellido_paterno")
        apellido_materno = request.form.get("apellido_materno")
        edad = int(request.form.get("edad"))
        semestre = int(request.form.get("semestre"))
        grupo = request.form.get("grupo")
        carrera = request.form.get("carrera")
        correo = request.form.get("correo")
        
        if not correo_valido(correo):
            flash("Correo inválido")
            return render_template("agregar.html")
        
        if estudiantes_col.find_one({"matricula": matricula}):
            flash("La matrícula ya existe")
            return render_template("agregar.html")
        
        nuevo_estudiante = {
            "matricula": matricula,
            "nombre": nombre,
            "apellido_paterno": apellido_paterno,
            "apellido_materno": apellido_materno,
            "edad": edad,
            "semestre": semestre,
            "grupo": grupo,
            "carrera": carrera,
            "correo": correo
        }
        
        estudiantes_col.insert_one(nuevo_estudiante)
        flash("Estudiante agregado exitosamente")
        return redirect(url_for("inicio"))
    
    return render_template("agregar.html")

@app.route("/editar/<id_est>", methods=["GET", "POST"])
def editar_estudiante(id_est):
    if estudiantes_col is None:
        return "Error: No hay conexión a la base de datos", 500
    
    estudiante = estudiantes_col.find_one({"_id": ObjectId(id_est)})
    if not estudiante:
        flash("Estudiante no encontrado")
        return redirect(url_for("inicio"))
    
    if request.method == "POST":
        matricula = request.form.get("matricula")
        nombre = request.form.get("nombre")
        apellido_paterno = request.form.get("apellido_paterno")
        apellido_materno = request.form.get("apellido_materno")
        edad = int(request.form.get("edad"))
        semestre = int(request.form.get("semestre"))
        grupo = request.form.get("grupo")
        carrera = request.form.get("carrera")
        correo = request.form.get("correo")
        
        if not correo_valido(correo):
            flash("Correo inválido")
            return render_template("editar.html", estudiante=estudiante)
        
        if estudiantes_col.find_one({"matricula": matricula, "_id": {"$ne": ObjectId(id_est)}}):
            flash("La matrícula ya existe")
            return render_template("editar.html", estudiante=estudiante)
        
        estudiantes_col.update_one(
            {"_id": ObjectId(id_est)},
            {"$set": {
                "matricula": matricula,
                "nombre": nombre,
                "apellido_paterno": apellido_paterno,
                "apellido_materno": apellido_materno,
                "edad": edad,
                "semestre": semestre,
                "grupo": grupo,
                "carrera": carrera,
                "correo": correo
            }}
        )
        flash("Estudiante actualizado exitosamente")
        return redirect(url_for("inicio"))
    
    return render_template("editar.html", estudiante=estudiante)

@app.route("/eliminar/<id_est>")
def eliminar_estudiante(id_est):
    if estudiantes_col is None:
        return "Error: No hay conexión a la base de datos", 500
    
    estudiantes_col.delete_one({"_id": ObjectId(id_est)})
    flash("Estudiante eliminado exitosamente")
    return redirect(url_for("inicio"))

if __name__ == "__main__":
    app.run(debug=True)