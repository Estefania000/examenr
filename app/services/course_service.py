from fastapi import HTTPException
from datetime import datetime
from app.repositories import course_repository as repo

def create_course(data):
    if not data.get("nombre") or not data.get("categoria"):
        raise HTTPException(status_code=400, detail="Datos incompletos")
    return repo.create(data)

def get_courses(categoria=None, fecha_inicio=None, fecha_fin=None):
    result = repo.get_all()

    if categoria:
        result = [c for c in result if c["categoria"] == categoria]

    if fecha_inicio and fecha_fin:
        fi = datetime.fromisoformat(fecha_inicio)
        ff = datetime.fromisoformat(fecha_fin)
        result = [c for c in result if fi <= c["fecha_creacion"] <= ff]

    return result

def update_course(id, data):
    course = repo.get_by_id(id)
    if not course:
        raise HTTPException(status_code=404, detail="Curso no encontrado")
    return repo.update(id, data)

def delete_course(id):
    course = repo.get_by_id(id)
    if not course:
        raise HTTPException(status_code=404, detail="Curso no encontrado")
    repo.delete(id)
    return {"message": "Curso eliminado"}