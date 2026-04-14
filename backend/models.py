from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, TIMESTAMP
from .database import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True)
    password_hash = Column(String(256))
    first_name = Column(String(50))
    last_name = Column(String(50))
    is_admin = Column(Boolean)

class Blog(Base):
    __tablename__ = "blog"

    blog_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    blog_name = Column(String(50))
    content = Column(Text)