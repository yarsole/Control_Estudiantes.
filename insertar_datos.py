from pymongo import MongoClient

# ========== CONEXIÓN DIRECTA ==========
MONGODB_URI = "mongodb+srv://yare:2510@yarsole.kfsfivn.mongodb.net/?appName=Yarsole"
client = MongoClient(MONGODB_URI)
db = client["control_estudiantes"]
estudiantes_col = db["estudiantes"]

# ========== DATOS DE EJEMPLO ==========
estudiantes = [
    {
        "matricula": "2024001",
        "nombre": "Diego",
        "apellido_paterno": "Fernández",
        "apellido_materno": "Cruz",
        "edad": 22,
        "semestre": 5,
        "grupo": "B",
        "carrera": "Programación",
        "correo": "diego.fernandez@email.com"
    },
    {
        "matricula": "2024002",
        "nombre": "Valentina",
        "apellido_paterno": "Torres",
        "apellido_materno": "Mendoza",
        "edad": 19,
        "semestre": 3,
        "grupo": "A",
        "carrera": "Marketing Digital",
        "correo": "valentina.torres@email.com"
    },
    {
        "matricula": "2024003",
        "nombre": "Emilio",
        "apellido_paterno": "Vega",
        "apellido_materno": "Salazar",
        "edad": 23,
        "semestre": 6,
        "grupo": "C",
        "carrera": "Biología",
        "correo": "emilio.vega@email.com"
    },
    {
        "matricula": "2024004",
        "nombre": "Camila",
        "apellido_paterno": "Reyes",
        "apellido_materno": "Ortiz",
        "edad": 20,
        "semestre": 4,
        "grupo": "A",
        "carrera": "Programación",
        "correo": "camila.reyes@email.com"
    },
    {
        "matricula": "2024005",
        "nombre": "Andrés",
        "apellido_paterno": "Castro",
        "apellido_materno": "Paredes",
        "edad": 21,
        "semestre": 5,
        "grupo": "B",
        "carrera": "Marketing Digital",
        "correo": "andres.castro@email.com"
    },
    {
        "matricula": "2024006",
        "nombre": "Sofía",
        "apellido_paterno": "Morales",
        "apellido_materno": "Flores",
        "edad": 18,
        "semestre": 2,
        "grupo": "C",
        "carrera": "Biología",
        "correo": "sofia.morales@email.com"
    },
    {
        "matricula": "2024007",
        "nombre": "Javier",
        "apellido_paterno": "Mendoza",
        "apellido_materno": "Gómez",
        "edad": 24,
        "semestre": 6,
        "grupo": "A",
        "carrera": "Programación",
        "correo": "javier.mendoza@email.com"
    },
    {
        "matricula": "2024008",
        "nombre": "Isabella",
        "apellido_paterno": "Quintero",
        "apellido_materno": "Ramos",
        "edad": 20,
        "semestre": 3,
        "grupo": "B",
        "carrera": "Marketing Digital",
        "correo": "isabella.quintero@email.com"
    }
]

# ========== INSERTAR DATOS ==========
try:
    # Limpiar datos anteriores
    estudiantes_col.delete_many({})
    print("🗑️ Datos anteriores eliminados")
    
    # Insertar nuevos datos
    resultado = estudiantes_col.insert_many(estudiantes)
    print(f"✅ ¡{len(resultado.inserted_ids)} estudiantes insertados correctamente!")
    
    # Mostrar los datos insertados
    print("\n📊 Estudiantes registrados:")
    for est in estudiantes_col.find():
        print(f"  - {est['matricula']}: {est['nombre']} {est['apellido_paterno']} ({est['carrera']})")
        
except Exception as e:
    print(f"❌ Error: {e}")