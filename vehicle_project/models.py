from sqlalchemy import Column, Integer, String, Float
from database import Base


class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_no = Column(String, unique=True, index=True)
    model = Column(String)
    vehicle_type = Column(String)
    days = Column(Integer)
    charges_per_day = Column(Float)