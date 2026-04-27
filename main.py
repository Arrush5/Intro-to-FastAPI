from fastapi import FastAPI
from pydantic import BaseModel
from pymongo import MongoClient

app = FastAPI()

# Connect to local MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["school_db"] 
students_collection = db["students"] 

class Student(BaseModel):
    id: int
    name: str
    grade: str

@app.get("/")
def read_root():
    return {"message": "Welcome to my FastAPI app!"}

@app.get("/students")
def get_students():
    # Fetch all students from the database. 
    # {"_id": 0} tells MongoDB to hide its internal ID, which doesn't play nicely with JSON
    students = list(students_collection.find({}, {"_id": 0}))
    return students

@app.post("/students")
def add_student(new_student: Student):
    # Convert Pydantic model to dictionary and insert it into the database
    student_dict = new_student.model_dump()
    students_collection.insert_one(student_dict)
    return {"message": "Student added successfully!", "student": new_student}

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    # Find the student by our custom 'id' and update their info
    result = students_collection.update_one(
        {"id": student_id}, 
        {"$set": updated_student.model_dump()}
    )
    
    # Check if a document was actually modified
    if result.modified_count == 0:
        return {"message": "Student not found or no changes made."}    
    return {"message": "Student updated successfully!", "student": updated_student}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    # Find the student by 'id' and delete them from the database
    result = students_collection.delete_one({"id": student_id})
    
    # Check if a document was actually deleted
    if result.deleted_count == 0:
        return {"message": "Student not found."}
    return {"message": f"Student {student_id} deleted successfully!"}