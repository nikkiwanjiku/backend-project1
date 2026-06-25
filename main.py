from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from registration.env.app.database import (
    create_tables,
    add_student,
    get_students,
    get_student,
    update_student,
    delete_student,
    add_teacher,
    get_teachers,
    get_teacher,
    update_teacher,
    delete_teacher,
    add_course,
    get_courses,
    get_course,
    update_course,
    delete_course
)

app = FastAPI(title="School Management API")

# Create database tables when the application starts
create_tables()


# ==========================
# Pydantic Models
# ==========================

class Student(BaseModel):
    name: str
    age: int
    email: str
    country: str
    id_number: int


class Teacher(BaseModel):
    name: str
    age: int
    email: str
    department: str
    salary: float


class Course(BaseModel):
    course_name: str
    course_code: str
    credit_hours: int
    semester: str
    lecturer: str


# ==========================
# Student Endpoints
# ==========================

@app.post("/students")
def register_student(student: Student):
    try:
        add_student(
            student.name,
            student.age,
            student.email,
            student.country,
            student.id_number
        )
        return {"message": "Student registered successfully"}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/students")
def all_students():
    return get_students()


@app.get("/students/{id_number}")
def one_student(id_number: int):
    student = get_student(id_number)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


@app.put("/students/{id_number}")
def edit_student(id_number: int, student: Student):

    if get_student(id_number) is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    update_student(
        id_number,
        student.name,
        student.age,
        student.email,
        student.country
    )

    return {"message": "Student updated successfully"}


@app.delete("/students/{id_number}")
def remove_student(id_number: int):

    if get_student(id_number) is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    delete_student(id_number)

    return {"message": "Student deleted successfully"}


# ==========================
# Teacher Endpoints
# ==========================

@app.post("/teachers")
def create_teacher(teacher: Teacher):

    try:
        add_teacher(
            teacher.name,
            teacher.age,
            teacher.email,
            teacher.department,
            teacher.salary
        )

        return {"message": "Teacher added successfully"}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/teachers")
def all_teachers():
    return get_teachers()


@app.get("/teachers/{teacher_id}")
def one_teacher(teacher_id: int):

    teacher = get_teacher(teacher_id)

    if teacher is None:
        raise HTTPException(
            status_code=404,
            detail="Teacher not found"
        )

    return teacher


@app.put("/teachers/{teacher_id}")
def edit_teacher(teacher_id: int, teacher: Teacher):

    if get_teacher(teacher_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Teacher not found"
        )

    update_teacher(
        teacher_id,
        teacher.name,
        teacher.age,
        teacher.email,
        teacher.department,
        teacher.salary
    )

    return {"message": "Teacher updated successfully"}


@app.delete("/teachers/{teacher_id}")
def remove_teacher(teacher_id: int):

    if get_teacher(teacher_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Teacher not found"
        )

    delete_teacher(teacher_id)

    return {"message": "Teacher deleted successfully"}


# ==========================
# Course Endpoints
# ==========================

@app.post("/courses")
def create_course(course: Course):

    try:
        add_course(
            course.course_name,
            course.course_code,
            course.credit_hours,
            course.semester,
            course.lecturer
        )

        return {"message": "Course created successfully"}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/courses")
def all_courses():
    return get_courses()


@app.get("/courses/{course_id}")
def one_course(course_id: int):

    course = get_course(course_id)

    if course is None:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    return course


@app.put("/courses/{course_id}")
def edit_course(course_id: int, course: Course):

    if get_course(course_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    update_course(
        course_id,
        course.course_name,
        course.course_code,
        course.credit_hours,
        course.semester,
        course.lecturer
    )

    return {"message": "Course updated successfully"}


@app.delete("/courses/{course_id}")
def remove_course(course_id: int):

    if get_course(course_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    delete_course(course_id)

    return {"message": "Course deleted successfully"}