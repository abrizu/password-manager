from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app import crud, models, schemas, database
from backend.app.utils import encryption
from backend.app.database import get_db

router = APIRouter(prefix="/passwords", tags=["Passwords"])

@router.post("/", response_model=schemas.PasswordOut)
def create_new_password(entry: schemas.PasswordCreate, db: Session = Depends(get_db)):
    owner_id = 1  # placeholder, replace with actual logged-in user later
    return crud.create_password(db=db, entry=entry, owner_id=owner_id)

@router.get("/", response_model=list[schemas.PasswordOut])
def get_all_passwords(db: Session = Depends(get_db)):
    owner_id = 1  # placeholder
    return crud.get_passwords(db=db, owner_id=owner_id)