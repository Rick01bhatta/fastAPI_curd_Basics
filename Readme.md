# fastAPI_curd_Basics

A beginner-friendly project demonstrating **CRUD (Create, Read, Update, Delete)** operations using **FastAPI**.  
This API manages a simple collection of teas and shows how to build and test REST APIs with FastAPI.

---

## 🚀 Features
- Built with **FastAPI** (high-performance Python framework).
- **CRUD endpoints** for managing teas:
  - `GET /` → Welcome message
  - `GET /teas` → Retrieve all teas
  - `POST /teas` → Add a new tea
  - `PUT /teas/{tea_id}` → Update a tea by ID
  - `DELETE /teas/{tea_id}` → Delete a tea by ID
- Data validation with **Pydantic models**.
- **Interactive API docs** available with:
  - Swagger UI → `/docs`
  - ReDoc → `/redoc`

---

## 🛠️ Tech Stack
- **Python 3.12+**
- **FastAPI**
- **Pydantic**
- **Uvicorn** (for running the server)

---


