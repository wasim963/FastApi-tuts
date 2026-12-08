from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

from ..schemas import UserCreate
from ..database import get_db
from ..models import User as UserModel

# get all users list with pagination
def get_users_list(
    db: Session = Depends(get_db),
    search: str | None = None,
    skip: int = 0,
    limit: int = 10
):
    query = db.query(UserModel)
    if search is not None:
        query = query.filter(UserModel.username.contains(search))
    return query.offset(skip).limit(limit).all()

# create a new user
def create_user(
    db: Session = Depends(get_db),
    user: UserCreate = None
):
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

# update an existing user
def update_user(
    db: Session = Depends(get_db),
    user: UserModel = None,
    data: UserCreate = None
):
    existing_user = db.query(UserModel).filter(UserModel.id != user.id and UserModel.email == data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    for field, value in data.items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user

# delete a user
def delete_user(
    db: Session = Depends(get_db),
    user: UserModel = None
):
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}