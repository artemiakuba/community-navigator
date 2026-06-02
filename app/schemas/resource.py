from typing import Optional
from pydantic import BaseModel


class ResourceCreate(BaseModel):
    name: str
    category: str
    address: str
    city: str
    state: str
    zip_code: str
    latitude: float
    longitude: float
    phone: Optional[str] = None
    website: Optional[str] = None


class ResourceResponse(ResourceCreate):
    id: int

    class Config:
        from_attributes = True