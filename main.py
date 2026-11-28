from fastapi import FastAPI
from .routers import users

app = FastAPI(title="My API")

app.include_router(users.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/posts")
async def get_posts():
    return {"message": "Getting all posts"}