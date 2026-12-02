from fastapi import FastAPI
from fastapi.params import Depends
from requests import Session

import Student
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

class StudentCreate(BaseModel):
    student_no: str = Field(..., min_length=1, max_length=20, description="学号")
    name: str = Field(..., min_length=1, max_length=50)
    age: int = Field(0, ge=0, le=150)
    email: EmailStr | None = None
    major: str = ""

@app.post("/api/students", status_code=201)
def create_student(data: StudentCreate, db: Session = Depends(get_db), get_db=None):
    # data 已被校验，直接用
    stu = Student(**data.model_dump())
    db.add(stu)
    db.commit()
    db.refresh(stu)
    return {"code": 0, "msg": "创建成功", "data": {"id": stu.id}}

if