from fastapi import HTTPException
from app.repositories import category_repository as repo

def create_category(data):
    if not data.get("nombre"):
        raise HTTPException(status_code=400, detail="Nombre requerido")
    return repo.create(data)