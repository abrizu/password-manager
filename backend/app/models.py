from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from backend.app.database import Base

# App users
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    passwords = relationship("Password", back_populates="owner")

# Site credentials / passwords
class Password(Base):
    __tablename__ = "passwords"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String)
    encrypted_password = Column(String)
    site = Column(String)
    site_user = Column(String)
    site_pass = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="passwords")

# Optional: track usage / categories
class Usage(Base):
    __tablename__ = "usage"
    id = Column(Integer, primary_key=True, index=True)
    password_id = Column(Integer, ForeignKey("passwords.id"))
    category = Column(String)
    notes = Column(String)