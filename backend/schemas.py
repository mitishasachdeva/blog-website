from pydantic import BaseModel


# todo: need to add all the columns/attributes requierd in the class
class LoginSchema(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    message: str
    user_id: int

class UserResponse(BaseModel):
    user_id: int
    username: str
    first_name: str | None
    last_name: str | None

    # class Config:
    #     from_attributes = True 


class BlogCreate(BaseModel):
    user_id: int
    blog_name: str
    content: str

class BlogResponse(BaseModel):
    blog_id: int
    blog_name: str
    content: str

    # class Config:
    #     from_attributes = True