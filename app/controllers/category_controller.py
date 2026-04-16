from fastapi import APIRouter
from app.services import category_service

router = APIRouter()

@router.post("/")
def create(data: dict):
    return category_service.create_category(data)