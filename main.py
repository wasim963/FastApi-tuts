from contextlib import asynccontextmanager

from fastapi import FastAPI
from . import models
from .database import engine
from .routers import users, posts, auth


@asynccontextmanager
async def lifespan(app: FastAPI):
    models.Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="My API", lifespan=lifespan)

app.include_router(users.router)
app.include_router(posts.router)
app.include_router(auth.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/posts")
async def get_posts():
    return {"message": "Getting all posts"}