from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..dependencies import get_current_user, get_post_or_404, pagination, get_own_post_or_403
from ..database import get_db
from ..models import Post as PostModel, User as UserModel
from ..schemas import Post, PostCreate, PostPatch, PostUpdate
from ..crud import posts as crud

router = APIRouter(prefix="/posts", tags=["posts"])

@router.get("/", response_model=list[Post])
async def get_posts(
    author_id: int | None = None,
    search: str | None = None,
    page: dict = Depends(pagination),
    db: Session = Depends(get_db)
):
    return crud.get_posts_list(db, author_id=author_id, search=search, skip=page["skip"], limit=page["limit"])

@router.get("/me", response_model=list[Post])
async def get_my_posts(
    current_user: UserModel = Depends(get_current_user),
    page: dict = Depends(pagination),
    db: Session = Depends(get_db)
):
    return crud.get_posts_list(db, author_id=current_user.id, search=None, skip=page["skip"], limit=page["limit"])

@router.get("/{post_id}", response_model=Post)
async def get_post(post: PostModel = Depends(get_post_or_404)):
    return post

@router.post("/", response_model=Post)
async def create_post(
    data: PostCreate,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    author_id = current_user.id
    if not author_id:
        raise HTTPException(status_code=400, detail="Author not found")
    return crud.create_post(db, data=data, author_id=author_id)

@router.put("/{post_id}", response_model=Post)
async def update_post(
    data: PostUpdate,
    post: PostModel = Depends(get_own_post_or_403),
    db: Session = Depends(get_db)
):
    return crud.update_post(db, post=post, data=data.model_dump())

@router.patch("/{post_id}", response_model=Post)
async def partially_update_post(
    data: PostPatch,
    post: PostModel = Depends(get_own_post_or_403),
    db: Session = Depends(get_db)
):
    return crud.update_post(db, post=post, data=data.model_dump(exclude_unset=True))

@router.delete("/{post_id}", response_model=Post)
async def delete_post(
    post: PostModel = Depends(get_own_post_or_403),
    db: Session = Depends(get_db)
):
    crud.delete_post(db, post=post)
    return post
