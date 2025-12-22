from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import auth, restaurant, menu, cart, order, rating, analytics

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Food Delivery System")

app.include_router(auth.router)
app.include_router(restaurant.router)
app.include_router(menu.router)
app.include_router(cart.router)
app.include_router(order.router)
app.include_router(rating.router)
app.include_router(analytics.router)
