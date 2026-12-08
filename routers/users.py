from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..dependencies import get_current_user, get_user_or_404, pagination
from ..database import get_db
from ..models import User as UserModel, Post as PostModel
from ..schemas import Post, User, UserCreate
from ..security import hash_password

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=list[User])
async def get_users(
    page: dict = Depends(pagination),
    db: Session = Depends(get_db)
):
    return db.query(UserModel).offset(page["skip"]).limit(page["limit"]).all()

# get current user info
@router.get("/me", response_model=User)
async def get_current_user_info(
    current_user: UserModel = Depends(get_current_user)
):
    return current_user

# get posts of a specific user 
@router.get("/{user_id}/posts", response_model=list[Post])
async def get_user_posts(
    user: UserModel = Depends(get_user_or_404),
    page: dict = Depends(pagination),
    db: Session = Depends(get_db)
):
    return db.query(PostModel).filter(PostModel.author_id == user.id).offset(page["skip"]).limit(page["limit"]).all()

@router.get("/{user_id}", response_model=User)
async def get_user(
    user: UserModel = Depends(get_user_or_404)  
):
    return user

@router.post("/", response_model=User)
async def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    hashed_password = hash_password(user.password)  # In a real application, you should hash the password before storing it
    db_user =  UserModel(name=user.name, email=user.email, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.put("/{user_id}", response_model=User)
async def update_user(
    data: UserCreate,
    user: UserModel = Depends(get_user_or_404),
    db: Session = Depends(get_db)
):
    user.name = data.name
    user.email = data.email
    db.commit()
    db.refresh(user)
    return user

@router.delete("/{user_id}", response_model=User)
async def delete_user(
    user: UserModel = Depends(get_user_or_404),
    db: Session = Depends(get_db)
):
    db.delete(user)
    db.commit()
    return user
