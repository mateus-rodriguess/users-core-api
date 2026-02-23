from datetime import datetime

from pydantic import BaseModel, EmailStr


class UserCreatedEventData(BaseModel):
    user_id: str | None
    first_name: str
    last_name: str
    email: EmailStr


class UserCreatedEvent(BaseModel):
    occurred_at: datetime
    data: UserCreatedEventData
