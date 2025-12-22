from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.menu import MenuItem
from app.schemas.menu import MenuCreate
from app.core.database import SessionLocal

router = APIRouter(prefix="/menu")

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.post("/{restaurant_id}")
def add_menu(restaurant_id: int, item: MenuCreate, db: Session = Depends(get_db)):
    m = MenuItem(name=item.name, price=item.price, restaurant_id=restaurant_id)
    db.add(m); db.commit()
    return m
