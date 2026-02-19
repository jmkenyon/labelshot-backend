from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Email
from pydantic import BaseModel



router = APIRouter()


class CollectEmailRequest(BaseModel):
    email: str

@router.post("/collect-email")
def collect_email(request: CollectEmailRequest, db: Session = Depends(get_db)):
    # Check if the email already exists
    existing_email = db.query(Email).filter(Email.email == request.email).first()
    if existing_email:
        raise HTTPException(status_code=400, detail="Email already exists")

    # Create a new CollectEmail entry
    new_email = Email(email=request.email)
    db.add(new_email)
    db.commit()
    db.refresh(new_email)

    return {"message": "Email collected successfully", "email": new_email.email}