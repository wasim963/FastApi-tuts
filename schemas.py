from pydantic import BaseModel, ConfigDict, Field

class UserCreate(BaseModel):    # what the client sends to the server when creating a new user
    name: str
    email: str
    password: str = Field(..., min_length=8, max_length=128)

class User(BaseModel):  # what the server sends to the client when returning user data
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    created_at: str

class PostCreate(BaseModel):  # what the client sends to the server when creating a new post
    title: str
    content: str

class PostUpdate(BaseModel):
    title: str
    content: str

class PostPatch(BaseModel):
    title: str | None = None
    content: str | None = None

class Post(BaseModel):  # what the server sends to the client when returning post data
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    author_id: int
    author: User
    created_at: str

class Token(BaseModel):
    access_token: str
    token_type: str
