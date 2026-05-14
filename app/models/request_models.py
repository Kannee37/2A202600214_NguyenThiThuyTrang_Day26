from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class SearchUserRequest(BaseModel):
    name: Optional[str] = None
    min_age: Optional[int] = Field(None, ge=0)
    max_age: Optional[int] = Field(None, ge=0)

class InsertUserRequest(BaseModel):
    name: str = Field(..., min_length=1)
    age: int = Field(..., gt=0)
    email: EmailStr
