from pydantic import BaseModel, EmailStr, Field , ConfigDict

class StudentCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    email: EmailStr
    age: int = Field(gt=0, le=100)

    model_config = ConfigDict(from_attributes=True)
class StudentUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=3,
        max_length=50
    )

    email: EmailStr | None = None

    age: int | None = Field(
        default=None,
        gt=0,
        le=100
    )

    model_config = ConfigDict(from_attributes=True)
class StudentResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    age: int

    model_config = ConfigDict(from_attributes=True)

   