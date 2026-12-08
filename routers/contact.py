# routers/contact.py
from fastapi import APIRouter, Depends, status
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from models import ContactMessage
from db.database import get_db  # you need a get_db function using sessionmaker

router = APIRouter()


class ContactForm(BaseModel):
    name: str
    email: EmailStr
    subject: str
    message: str


@router.post("/contact", status_code=status.HTTP_201_CREATED)
def submit_contact_form(contact: ContactForm, db: Session = Depends(get_db)):
    new_message = ContactMessage(
        name=contact.name,
        email=contact.email,
        subject=contact.subject,
        message=contact.message
    )
    db.add(new_message)
    db.commit()
    db.refresh(new_message)
    return {"message": "Contact form submitted successfully"}
