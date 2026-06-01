from app.database import SessionLocal
from app.models.resource import Resource

db = SessionLocal()

resources = [
    Resource(
        name="Hayward Food Pantry",
        category="Food",
        address="123 Main St",
        city="Hayward",
        state="CA",
        zip_code="94541",
        latitude=37.6688,
        longitude=-122.0808,
        phone="555-1111",
        website="https://example.com"
    ),
    Resource(
        name="Open Door Shelter",
        category="Housing",
        address="456 Oak Ave",
        city="Hayward",
        state="CA",
        zip_code="94541",
        latitude=37.6701,
        longitude=-122.0819,
        phone="555-2222",
        website="https://example.com"
    )
]

for resource in resources:
    db.add(resource)

db.commit()

print("Database seeded successfully")