from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.infra.db import SessionLocal
from app.infra.user_repo_impl import UserRepoImpl
from app.application.user_service import UserService

router = APIRouter(prefix="/users")

def get_service():
    db: Session = SessionLocal()
    try:
        yield UserService(UserRepoImpl(db))
    finally:
        db.close()

@router.post("/")
def create(name: str, email: str, service: UserService = Depends(get_service)):
    return service.create(name, email)

@router.get("/")
def get_all(service: UserService = Depends(get_service)):
    return service.get_all()

@router.get("/{user_id}")
def get_one(user_id: int, service: UserService = Depends(get_service)):
    user = service.get(user_id)
    if not user:
        raise HTTPException(404)
    return user

@router.put("/{user_id}")
def update(user_id: int, name: str, email: str, service: UserService = Depends(get_service)):
    user = service.update(user_id, name, email)
    if not user:
        raise HTTPException(404)
    return user

@router.delete("/{user_id}")
def delete(user_id: int, service: UserService = Depends(get_service)):
    if not service.delete(user_id):
        raise HTTPException(404)
    return {"ok": True}