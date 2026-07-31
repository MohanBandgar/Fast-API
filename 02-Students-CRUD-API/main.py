from contextlib import asynccontextmanager
from fastapi import FastAPI
from pydantic import BaseModel

# Import your local db_bkup.py file module
import db

print("👉 STEP 1: Script loaded")

# 1. Define the modern lifespan manager to create tables on startup
# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     print("👉 STEP 2: Creating database tables...")
#     db_bkup.create_table()
#     yield  # 🟢 The server boots up and handles API requests here
#     print("👉 STEP 3: Shutting down application...")

# 2. Pass the lifespan manager directly into your FastAPI application instance
app = FastAPI()

# 3. Define your Pydantic validation schema
class Student(BaseModel):
    name: str
    course: str
    fee: float

@app.post("/student")
def create_student(student: Student):
    # Sends validated JSON directly to your fixed MySQL function
    return db.create_student(student)

@app.get("/students")
def get_all_students():
    return db.get_students()
