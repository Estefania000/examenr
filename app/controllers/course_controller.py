from fastapi import APIRouter
from app.services import course_service

router = APIRouter()

@router.post("/")
def create(data: dict):
    return course_service.create_course(data)

@router.get("/")
def get(categoria: int = None, fecha_inicio: str = None, fecha_fin: str = None):
    return course_service.get_courses(categoria, fecha_inicio, fecha_fin)

@router.put("/{id}")
def update(id: int, data: dict):
    return course_service.update_course(id, data)

@router.delete("/{id}")
def delete(id: int):
    return course_service.delete_course(id)