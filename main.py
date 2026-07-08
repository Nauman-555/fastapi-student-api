from fastapi import FastAPI
from pydantic import BaseModel
from typing import List


app = FastAPI()

class Student(BaseModel):
    id: int
    name: str
    department: str
    semester: int
    cgpa: float

students: List[Student] = []

@app.get("/")
def read_data():
    return {"Message":"Welcome to Student's Management Page"}

# @app.get("/students")
# def students_data():
#     return students
# we have deleted it as we can't call same address twice.

@app.get("/students/count")
def count_students():
    result = len(students)
    return {"total students ": result}

@app.get("/students")
def get_students(department: str = None, semester: int = None):
    result = []
    for student in students:
        if department is None and semester is None:
            result.append(student)
        elif  department is None and semester is not None:
            if student.semester == semester:
                result.append(student)
            
        elif  department is not None and semester is None:
            if student.department == department:
                result.append(student)
           
            
        elif department is not None and semester is not None:
            if student.department == department and student.semester == semester:
                result.append(student)
            
            
            
    return result 
        

@app.get("/students/{student_id}")
def get_particular_student(student_id: int):
    for student in students:               # enumerate is useful in PUT and Delete....Enumerate gives both index and value.
        if student.id == student_id:
            return student
    return{"error": "No such student found"}

@app.post("/students")
def add_students(student: Student):
    students.append(student)
    return student

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    for index, student in enumerate(students):
        if student.id == student_id:
            students[index] = updated_student
            return updated_student
    return {"error": "Student not found"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student.id == student_id:
            deleted_student = students.pop(index)
            return deleted_student
    return {"error": "Student not found"}
    