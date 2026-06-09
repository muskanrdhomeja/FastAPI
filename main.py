from fastapi import FastAPI

app = FastAPI()

# Temporary database
students = []

# Home API
@app.get("/")
def home():
    return {"message": "Student CRUD API"}

# CREATE
@app.post("/students")
def create_student(student: dict):
    students.append(student)
    return {
        "message": "Student added successfully",
        "student": student
    }

# READ
@app.get("/students")
def get_students():
    return students

# UPDATE
@app.put("/students/{student_id}")
def update_student(student_id: int, student: dict):
    if student_id < len(students):
        students[student_id] = student
        return {
            "message": "Student updated successfully",
            "student": student
        }
    return {"message": "Student not found"}

# DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id < len(students):
        deleted = students.pop(student_id)
        return {
            "message": "Student deleted successfully",
            "student": deleted
        }
    return {"message": "Student not found"}