from datetime import datetime

from pydantic import BaseModel, EmailStr


class UserCreatedEvent(BaseModel):
    user_id: str | None
    first_name: str
    last_name: str
    email: EmailStr
    occurred_at: datetime
