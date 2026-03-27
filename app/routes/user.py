
from fastapi import APIRouter
from app.database import SessionLocal
from app.models import User

router = APIRouter(prefix="/users")

@router.post("/")
def create_user(name: str, age: int):
    db = SessionLocal()
    user = User(name=name, age=age)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.get("/")
def get_users():
    db = SessionLocal()
    return db.query(User).all()
