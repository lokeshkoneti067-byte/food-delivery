from fastapi import APIRouter

router = APIRouter(prefix="/rating")

@router.post("/")
def rate(order_id: int, rating: int):
    return {"order_id": order_id, "rating": rating}
