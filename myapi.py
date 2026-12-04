from fastapi import FastAPI, Path
from src.parse import parsing

parsing = parsing('./Student.txt')

app = FastAPI()
@app.get('/')
def index():
    return {"name": "main"}

@app.get("/student")
def get_full_student():
    return parsing

@app.get("/student/{id}")
def get_student(id: str = Path(None, description="The Id of student you want view")):
    return parsing[id]