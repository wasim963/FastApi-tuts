from pydantic import BaseModel, ConfigDict, Field

class UserCreate(BaseModel):    # what the client sends to the server when creating a new user
    name: str
    email: str
    # password: str = Field(..., min_length=8, max_length=128)

class User(BaseModel):  # what the server sends to the client when returning user data
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
