from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.models.resource import Resource
from app.routes.resources import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Community Resource Navigator"
)

app.include_router(
    router,
    prefix="/resources",
    tags=["Resources"]
)

@app.get("/")
def home():
    return {
        "message": "API Running"
    }
