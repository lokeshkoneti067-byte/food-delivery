from fastapi import APIRouter

router = APIRouter(prefix="/analytics")

@router.get("/top-restaurants")
def top_restaurants():
    return [{"restaurant": "Demo Hotel", "orders": 120}]
