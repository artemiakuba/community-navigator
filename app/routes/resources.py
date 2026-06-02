from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.services.distance import calculate_distance
from app.database import get_db
from app.schemas.resource import ResourceCreate
from fastapi import HTTPException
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
@router.post("/")
def create_resource(
        resource: ResourceCreate,
        db: Session = Depends(get_db)
):
    new_resource = Resource(
        name=resource.name,
        category=resource.category,
        address=resource.address,
        city=resource.city,
        state=resource.state,
        zip_code=resource.zip_code,
        latitude=resource.latitude,
        longitude=resource.longitude,
        phone=resource.phone,
        website=resource.website
    )

    db.add(new_resource)
    db.commit()
    db.refresh(new_resource)

    return new_resource
@router.put("/{resource_id}")
def update_resource(
        resource_id: int,
        updated_resource: ResourceCreate,
        db: Session = Depends(get_db)
):
    resource = (
        db.query(Resource)
        .filter(Resource.id == resource_id)
        .first()
    )

    if not resource:
        raise HTTPException(
            status_code=404,
            detail="Resource not found"
        )

    resource.name = updated_resource.name
    resource.category = updated_resource.category
    resource.address = updated_resource.address
    resource.city = updated_resource.city
    resource.state = updated_resource.state
    resource.zip_code = updated_resource.zip_code
    resource.latitude = updated_resource.latitude
    resource.longitude = updated_resource.longitude
    resource.phone = updated_resource.phone
    resource.website = updated_resource.website

    db.commit()
    db.refresh(resource)

    return resource
@router.delete("/{resource_id}")
def delete_resource(
        resource_id: int,
        db: Session = Depends(get_db)
):
    resource = (
        db.query(Resource)
        .filter(Resource.id == resource_id)
        .first()
    )

    if not resource:
        raise HTTPException(
            status_code=404,
            detail="Resource not found"
        )

    db.delete(resource)
    db.commit()

    return {
        "message": "Resource deleted successfully"
    }