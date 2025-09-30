
from fastapi import APIRouter
from presentation.http.users_router import router as users_router
from presentation.http.todos_router import router as todos_router

api = APIRouter(prefix="/api")
api.include_router(users_router, prefix="/users", tags=["users"])
api.include_router(todos_router, prefix="/todos", tags=["todos"])
