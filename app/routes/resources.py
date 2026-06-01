from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.services.distance import calculate_distance
from app.database import get_db
from app.models.resource import Resource

router = APIRouter()

@router.get("/nearby")
def get_nearby_resources(
        lat: float,
        lon: float,
        db: Session = Depends(get_db)
):
    resources = db.query(Resource).all()

    results = []

    for resource in resources:

        distance = calculate_distance(
            lat,
            lon,
            resource.latitude,
            resource.longitude
        )

        results.append({
            "id": resource.id,
            "name": resource.name,
            "category": resource.category,
            "distance_miles": round(distance, 2)
        })

    results.sort(
        key=lambda x: x["distance_miles"]
    )

    return results
@router.get("/")
def get_resources(
        db: Session = Depends(get_db)
):
    return db.query(Resource).all()


@router.get("/category/{category}")
def get_resources_by_category(
        category: str,
        db: Session = Depends(get_db)
):
    return (
        db.query(Resource)
        .filter(Resource.category == category)
        .all()
    )