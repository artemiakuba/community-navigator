from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from app.database import Base


class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    category = Column(String, nullable=False)

    address = Column(String)

    city = Column(String)

    state = Column(String)

    zip_code = Column(String)

    latitude = Column(Float)

    longitude = Column(Float)

    phone = Column(String)

    website = Column(String)