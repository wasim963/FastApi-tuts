from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..dependencies import pagination
from ..database import get_db
from ..models import User as UserModel
from ..schemas import User, UserCreate

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=list[User])
async def get_users(
    page: dict = Depends(pagination),
    db: Session = Depends(get_db)
):
    return db.query(UserModel).offset(page["skip"]).limit(page["limit"]).all()

@router.get("/{user_id}", response_model=User)
async def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    return db.query(UserModel).filter(UserModel.id == user_id).first()  

@router.post("/", response_model=User)
async def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    db_user =  UserModel(name=user.name, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.put("/{user_id}", response_model=User)
async def update_user(
    user_id: int,
    user: UserCreate,
    db: Session = Depends(get_db)
):
    db_user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if db_user:
        db_user.name = user.name
        db_user.email = user.email
        db.commit()
        db.refresh(db_user)
    return db_user  

@router.delete("/{user_id}", response_model=User)
async def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    db_user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
    return db_user
