from datetime import datetime

courses = []
id_counter = 1

def create(data):
    global id_counter
    course = {
        "id": id_counter,
        "nombre": data["nombre"],
        "descripcion": data.get("descripcion"),
        "categoria": data["categoria"],
        "precio": data.get("precio"),
        "fecha_creacion": datetime.now()
    }
    id_counter += 1
    courses.append(course)
    return course

def get_all():
    return courses

def get_by_id(id):
    return next((c for c in courses if c["id"] == id), None)

def update(id, data):
    course = get_by_id(id)
    if course:
        course.update(data)
    return course

def delete(id):
    global courses
    courses = [c for c in courses if c["id"] != id]