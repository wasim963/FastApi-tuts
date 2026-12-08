from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..dependencies import get_current_user, get_post_or_404, pagination, get_own_post_or_403
from ..database import get_db
from ..models import Post as PostModel, User as UserModel
from ..schemas import Post, PostCreate, PostPatch, PostUpdate

router = APIRouter(prefix="/posts", tags=["posts"])

@router.get("/", response_model=list[Post])
async def get_posts(
    page: dict = Depends(pagination),
    db: Session = Depends(get_db)
):
    return db.query(PostModel).offset(page["skip"]).limit(page["limit"]).all()

@router.get("/me", response_model=list[Post])
async def get_my_posts(
    current_user: UserModel = Depends(get_current_user),
    page: dict = Depends(pagination),
    db: Session = Depends(get_db)
):
    return db.query(PostModel).filter(PostModel.author_id == current_user.id).offset(page["skip"]).limit(page["limit"]).all()

@router.get("/{post_id}", response_model=Post)
async def get_post(post: PostModel = Depends(get_post_or_404)):
    return post

@router.post("/", response_model=Post)
async def create_post(
    post: PostCreate,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    author_id = current_user.id
    if not author_id:
        raise HTTPException(status_code=400, detail="Author not found")
    db_post =  PostModel(title=post.title, content=post.content, author_id=author_id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

@router.put("/{post_id}", response_model=Post)
async def update_post(
    data: PostUpdate,
    post: PostModel = Depends(get_own_post_or_403),
    db: Session = Depends(get_db)
):
    for field, value in data.model_dump().items():
        setattr(post, field, value)
    db.commit()
    db.refresh(post)
    return post

@router.patch("/{post_id}", response_model=Post)
async def partially_update_post(
    data: PostPatch,
    post: PostModel = Depends(get_own_post_or_403),
    db: Session = Depends(get_db)
):
    update_data = data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        if value is None:
            raise HTTPException(
                status_code=422,
                detail=f"{field} cannot be null"
            )

    for field, value in update_data.items():
        setattr(post, field, value)
    db.commit()
    db.refresh(post)
    return post

@router.delete("/{post_id}", response_model=Post)
async def delete_post(
    post: PostModel = Depends(get_own_post_or_403),
    db: Session = Depends(get_db)
):
    db.delete(post)
    db.commit()
    return post
