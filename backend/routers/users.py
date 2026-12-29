from fastapi import APIRouter
from schemas import UserCreate

router = APIRouter()


@router.post("/signup")
def make_user(user: UserCreate):
    return{ "message": "user created" + user.username }
