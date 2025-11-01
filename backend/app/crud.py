from sqlalchemy.orm import Session
from backend.app import models, schemas
from backend.app.utils.encryption import encrypt_password

def create_password(db: Session, entry: schemas.PasswordCreate, owner_id: int):
    encrypted_site_pass = encrypt_password(entry.site_pass)
    db_entry = models.Password(
        username=entry.username,
        encrypted_password=entry.password,
        site=entry.site,
        site_user=entry.site_user,
        site_pass=encrypted_site_pass,
        owner_id=owner_id
    )
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry

def get_passwords(db: Session, owner_id: int):
    return db.query(models.Password).filter(models.Password.owner_id == owner_id).all()