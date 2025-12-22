from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.restaurant import Restaurant
from app.core.database import SessionLocal

router = APIRouter(prefix="/restaurants")

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.post("/")
def create_restaurant(name: str, owner_id: int, db: Session = Depends(get_db)):
    r = Restaurant(name=name, owner_id=owner_id)
    db.add(r); db.commit()
    return r

@router.get("/")
def list_restaurants(db: Session = Depends(get_db)):
    return db.query(Restaurant).all()
