from pydantic import BaseModel, EmailStr

class EmailNotification(BaseModel):
    to_email: EmailStr
    subject: str
    message: str
