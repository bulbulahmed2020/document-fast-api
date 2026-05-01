from fastapi import FastAPI
from .db.database import Base, engine
from .models import User, Document
from .routes import auth, document

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(document.router)

@app.get("/")
def home():
    return {"message": "API Running"}