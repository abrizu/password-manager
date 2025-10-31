from fastapi import FastAPI
from backend.app.database import Base, engine
from backend.app.routers import users, passwords

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Password Manager API")

app.include_router(users.router)
app.include_router(passwords.router)
