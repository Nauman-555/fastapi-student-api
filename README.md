# Student Management API

A REST API built with **FastAPI** to manage student records. This project demonstrates CRUD operations along with filtering using query parameters and retrieving individual records using path parameters.

## Features

* Add a new student
* Retrieve all students
* Retrieve a student by ID
* Update student information
* Delete a student
* Count total students
* Filter students by department
* Filter students by semester
* Filter students by both department and semester

## Tech Stack

* Python
* FastAPI
* Pydantic

## API Endpoints

| Method | Endpoint                             | Description                            |
| ------ | ------------------------------------ | -------------------------------------- |
| GET    | `/`                                  | Welcome message                        |
| GET    | `/students`                          | Get all students                       |
| GET    | `/students?department=CS`            | Filter by department                   |
| GET    | `/students?semester=5`               | Filter by semester                     |
| GET    | `/students?department=CS&semester=5` | Filter by both department and semester |
| GET    | `/students/count`                    | Count total students                   |
| GET    | `/students/{student_id}`             | Get a student by ID                    |
| POST   | `/students`                          | Add a new student                      |
| PUT    | `/students/{student_id}`             | Update a student                       |
| DELETE | `/students/{student_id}`             | Delete a student                       |

## Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the development server:

```bash
uvicorn main:app --reload
```

Visit the interactive API documentation:

* Swagger UI: `http://127.0.0.1:8000/docs`
* ReDoc: `http://127.0.0.1:8000/redoc`

## Learning Objectives

This project demonstrates:

* FastAPI routing
* CRUD operations
* Path parameters
* Query parameters
* Request validation using Pydantic
* Building REST APIs with Python
