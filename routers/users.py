from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import User

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=list[User])
async def get_users(
    db: Session = Depends(get_db)
):
    return db.query(User).all()
