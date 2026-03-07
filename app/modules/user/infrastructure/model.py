from typing import Annotated

from pydantic import BaseModel, BeforeValidator, ConfigDict, EmailStr, Field

PyObjectId = Annotated[str, BeforeValidator(str)]


class UserCreate(BaseModel):
    first_name: str = Field(..., frozen=True)
    last_name: str = Field(...)
    email: EmailStr = Field(...)


class UserResponse(BaseModel):
    id: PyObjectId = Field(alias="_id")
    first_name: str
    last_name: str
    email: EmailStr

    model_config = ConfigDict(populate_by_name=True)


class UsersResponseData(BaseModel):
    total: int | None
    data: list[UserResponse] | None


class UserResponseData(BaseModel):
    data: UserResponse | None


class UserLogin(BaseModel):
    email: EmailStr
    password: str
