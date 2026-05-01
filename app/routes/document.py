import os
import uuid
import shutil

from fastapi import APIRouter, Depends, Query, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session

from app.core.auth import get_current_user, get_db
from app.core.config import settings
from app.crud import document as doc_crud

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/upload")
def upload_document(
    title: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    #  Validate file type
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    #  Create upload directory
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

    #  Generate unique filename
    file_ext = file.filename.split(".")[-1]
    unique_name = f"{uuid.uuid4()}.{file_ext}"

    file_path = os.path.join(settings.UPLOAD_DIR, unique_name)

    #  Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    #  Save to DB (store relative path only)
    relative_path = f"/uploads/{unique_name}"

    doc = doc_crud.create_document(
        db,
        title=title,
        file_path=relative_path,
        user_id=current_user.id
    )

    return {
        "success": True,
        "message": "File uploaded successfully",
        "data": {
            "id": doc.id,
            "title": doc.title,
            "file_url": relative_path
        }
    }



@router.get("/")
def get_documents(
    page: int = Query(1, ge=1),
    limit: int = Query(10, le=100),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    skip = (page - 1) * limit

    documents = doc_crud.get_documents_by_user(
        db,
        user_id=current_user.id,
        skip=skip,
        limit=limit
    )

    total = doc_crud.count_documents_by_user(db, current_user.id)

    return {
        "success": True,
        "message": "Documents fetched successfully",
        "data": {
            "total": total,
            "page": page,
            "limit": limit,
            "documents": [
                {
                    "id": doc.id,
                    "title": doc.title,
                    "file_url": doc.file_path
                }
                for doc in documents
            ]
        }
    }