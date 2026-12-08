from fastapi import Depends
from requests import post
from sqlalchemy.orm import Session

from ..schemas import PostCreate

from ..database import get_db
from ..dependencies import get_current_user, pagination
from ..models import Post as PostModel

# get all posts with pagination
def get_posts_list(
    db: Session = Depends(get_db),
    author_id: int | None = None,
    search: str | None = None,
    skip: int = 0,
    limit: int = 10
):
    query = db.query(PostModel)
    if author_id is not None:
        query = query.filter(PostModel.author_id == author_id)
    if search is not None:
        query = query.filter(PostModel.title.contains(search))
    return query.offset(skip).limit(limit).all()

# create a new post
def create_post(
    db: Session = Depends(get_db),
    data: PostCreate = None,
    author_id: int = None
):
    db_post = PostModel(title=data.title, content=data.content, author_id=author_id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

# update an existing post
def update_post(
    db: Session = Depends(get_db),
    post: PostModel = None,
    data: PostCreate = None
):
    for field, value in data.items():
        setattr(post, field, value)
    db.commit()
    db.refresh(post)
    return post

# delete a post
def delete_post(
    db: Session = Depends(get_db),
    post: PostModel = None
):
    db.delete(post)
    db.commit()
    return {"message": "Post deleted successfully"}
