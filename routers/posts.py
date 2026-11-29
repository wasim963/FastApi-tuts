from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..dependencies import pagination
from ..database import get_db
from ..models import Post as PostModel, User as UserModel
from ..schemas import Post, PostCreate

router = APIRouter(prefix="/posts", tags=["posts"])

@router.get("/", response_model=list[Post])
async def get_posts(
    page: dict = Depends(pagination),
    db: Session = Depends(get_db)
):
    return db.query(PostModel).offset(page["skip"]).limit(page["limit"]).all()

@router.get("/{post_id}", response_model=Post)
async def get_post(
    post_id: int,
    db: Session = Depends(get_db)
):
    post = db.query(PostModel).filter(PostModel.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return db.query(PostModel).filter(PostModel.id == post_id).first()  

@router.post("/", response_model=Post)
async def create_post(
    post: PostCreate,
    db: Session = Depends(get_db)
):
    author = db.query(UserModel).filter(UserModel.id == post.author_id).first()
    if not author:
        raise HTTPException(status_code=400, detail="Author not found")
    db_post =  PostModel(title=post.title, content=post.content, author_id=post.author_id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

@router.put("/{post_id}", response_model=Post)
async def update_post(
    post_id: int,
    post: PostCreate,
    db: Session = Depends(get_db)
):
    db_post = db.query(PostModel).filter(PostModel.id == post_id).first()
    if not db_post:
        raise HTTPException(status_code=404, detail="Post not found")
    author = db.query(UserModel).filter(UserModel.id == post.author_id).first()
    if not author:
        raise HTTPException(status_code=400, detail="Only the author of the post can update it")
    db_post.title = post.title
    db_post.content = post.content
    db_post.author_id = post.author_id
    db.commit()
    db.refresh(db_post)
    return db_post  

@router.delete("/{post_id}", response_model=Post)
async def delete_post(
    post_id: int,
    db: Session = Depends(get_db)
):
    db_post = db.query(PostModel).filter(PostModel.id == post_id).first()
    if not db_post:
        raise HTTPException(status_code=404, detail="Post not found")
    author = db.query(UserModel).filter(UserModel.id == db_post.author_id).first()
    if not author:
        raise HTTPException(status_code=400, detail="Only the author of the post can delete it")
    db.delete(db_post)
    db.commit()
    return db_post
