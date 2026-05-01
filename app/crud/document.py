from app.models.document import Document

def create_document(db, title, file_path, user_id):
    doc = Document(
        title=title,
        file_path=file_path,
        user_id=user_id
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return doc


def get_documents_by_user(db, user_id, skip=0, limit=10):
    return db.query(Document)\
        .filter(Document.user_id == user_id)\
        .offset(skip)\
        .limit(limit)\
        .all()


def count_documents_by_user(db, user_id):
    return db.query(Document)\
        .filter(Document.user_id == user_id)\
        .count()

