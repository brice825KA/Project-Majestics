from fastapi import FastAPI, Path
from src.parse import parsing
from typing import Optional
from pydantic import BaseModel

parsing = parsing('./Student.txt')


class Student(BaseModel):
    name : str
    age: int
    city: str
    score: int

app = FastAPI()
# Path
@app.get('/')
def index():
    return {"name": "main"}

@app.get("/student")
def get_full_student():
    return parsing

@app.get("/student/{id}")
def get_student(id: int = 0):
    if id <= 0:
        return None
    return parsing[id]

# query paramator

@app.get("/student-name")
def get_by_name(name: Optional[str] = None):
    for case in parsing:
        if parsing[case]["name"] == name:
            return parsing[case]
    return {"Data": "Note found"}

@app.get("/student-name/{id}")
def get_by_name(*, id: int = None, name: Optional[str] = None):
    for case in parsing:
        if parsing[case]["name"] == name:
            return parsing[case]
    return {"Data": "Note found"}

@app.post("/create-student/{id}")
def create_student(id: int, student : Student):
    if id in parsing:
        return {"Error": "Student already exist"}
    parsing[id] = student
    return parsing[id]