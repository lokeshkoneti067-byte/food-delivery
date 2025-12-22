from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.cart import CartItem
from app.core.database import SessionLocal

router = APIRouter(prefix="/cart")

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.post("/add")
def add_to_cart(user_id: int, menu_item_id: int, qty: int, db: Session = Depends(get_db)):
    c = CartItem(user_id=user_id, menu_item_id=menu_item_id, quantity=qty)
    db.add(c); db.commit()
    return c
