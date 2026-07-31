from contextlib import asynccontextmanager
from fastapi import FastAPI
from pydantic import BaseModel
from uvicorn import lifespan

import db_bkup

print("👉 STEP 1: Script loaded")
app = FastAPI()


@app.on_event("startup")
def setup():
    db_bkup.create_table()

class Student(BaseModel):
    name: str
    course: str
    fee:float

@app.post("/student")
def create_student(student: Student):
    return db_bkup.create_student(student)

@app.get("/students")
def get_all_students():
    return db_bkup.get_students()