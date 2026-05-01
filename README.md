# 📄 Document Upload API (FastAPI)

A production-ready FastAPI backend for:

* User Authentication (JWT)
* PDF Upload
* Document Management
* Protected Routes

## 🚀 Features

* Register & Login (JWT authentication)
* Upload PDF files
* Store files locally
* Get user-specific documents
* Pagination support
* Clean API response structure

## 🛠 Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* JWT Authentication

## 📂 API Endpoints

### Auth

* POST /auth/register
* POST /auth/login

### Documents

* POST /documents/upload
* GET /documents

## ⚙️ Setup

```bash
git clone <repo>
cd document-api
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## 🔐 Environment Variables

Create `.env` file:

```
DATABASE_URL=postgresql://user:password@localhost/db
SECRET_KEY=your_secret
UPLOAD_DIR=app/uploads
```

---

## 📌 Future Improvements

* File size validation
* Delete document API
* AI-based document search
