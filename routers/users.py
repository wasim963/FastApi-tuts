from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..dependencies import get_current_user, get_user_or_404, pagination
from ..database import get_db
from ..models import User as UserModel, Post as PostModel
from ..schemas import Post, User, UserCreate
from ..security import hash_password
from ..crud import users as crud, posts as post_crud

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=list[User])
async def get_users(
    page: dict = Depends(pagination),
    db: Session = Depends(get_db)
):
    return crud.get_users_list(db, user=None, search=None, skip=page["skip"], limit=page["limit"])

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
    search: str | None = None,
    page: dict = Depends(pagination),
    db: Session = Depends(get_db)
):
    return post_crud.get_posts_list(db, author_id=user.id, search=search, skip=page["skip"], limit=page["limit"])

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
    return crud.create_user(db, db_user)

@router.put("/{user_id}", response_model=User)
async def update_user(
    data: UserCreate,
    user: UserModel = Depends(get_user_or_404),
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if user.id != current_user.id:
        raise HTTPException(status_code=403, detail="You can only update your own account")
    return crud.update_user(db, user, data)

@router.delete("/{user_id}", response_model=User)
async def delete_user(
    user: UserModel = Depends(get_user_or_404),
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if user.id != current_user.id:
        raise HTTPException(status_code=403, detail="You can only delete your own account")
    return crud.delete_user(db, user)
