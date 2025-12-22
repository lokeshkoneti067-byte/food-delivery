from sqlalchemy import Column, Integer, ForeignKey
from app.core.database import Base

class CartItem(Base):
    __tablename__ = "cart_items"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    menu_item_id = Column(Integer)
    quantity = Column(Integer)
