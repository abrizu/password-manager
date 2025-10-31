from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app import models, schemas, database, encryption

router = APIRouter(prefix="/passwords", tags=["Passwords"])

@router.post("/", response_model=schemas.PasswordOut)
def create_password(entry: schemas.PasswordCreate, db: Session = Depends(database.get_db)):
    encrypted_pw = encryption.encrypt_password(entry.password)
    new_entry = models.Password(site=entry.site, username=entry.username, encrypted_password=encrypted_pw)
    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)
    return new_entry
