from datetime import datetime
from typing import Any

from pydantic import BaseModel, EmailStr, Field


class StandardResponse(BaseModel):
    success: bool
    message: str | None
    data: Any


class UserBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)


class UserRead(BaseModel):
    id: int
    name: str
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True


class CourseBase(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str | None = None
    workload: int = Field(gt=0)


class CourseCreate(CourseBase):
    pass


class CourseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = None
    workload: int | None = Field(default=None, gt=0)


class CourseRead(BaseModel):
    id: int
    title: str
    description: str | None
    workload: int

    class Config:
        from_attributes = True


class EnrollmentCreate(BaseModel):
    user_id: int
    course_id: int


class EnrollmentRead(BaseModel):
    id: int
    user_id: int
    course_id: int
    enrolled_at: datetime

    class Config:
        from_attributes = True


class UserWithCourses(BaseModel):
    user: UserRead
    courses: list[CourseRead]


