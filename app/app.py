from fastapi import FastAPI
from app.controllers import course_controller, category_controller

app = FastAPI()

app.include_router(course_controller.router, prefix="/courses")
app.include_router(category_controller.router, prefix="/categories")