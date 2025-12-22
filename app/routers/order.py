from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.order import Order
from app.models.cart import CartItem
from app.core.database import SessionLocal

router = APIRouter(prefix="/orders")

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.post("/")
def place_order(user_id: int, db: Session = Depends(get_db)):
    cart = db.query(CartItem).filter(CartItem.user_id == user_id).all()
    total = sum(c.quantity * 100 for c in cart)
    order = Order(user_id=user_id, total=total)
    db.add(order)
    db.query(CartItem).filter(CartItem.user_id == user_id).delete()
    db.commit()
    return order
