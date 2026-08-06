from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud
import schemas
from database import SessionLocal

router = APIRouter(
    prefix="/vehicle",
    tags=["Vehicle"]
)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create Vehicle
@router.post("/")
def create(
    vehicle: schemas.VehicleCreate,
    db: Session = Depends(get_db)
):
    return crud.create_vehicle(db, vehicle)


# Get All Vehicles
@router.get("/")
def read(db: Session = Depends(get_db)):
    return crud.get_vehicles(db)


# Delete Vehicle
@router.delete("/{vehicle_id}")
def delete(
    vehicle_id: int,
    db: Session = Depends(get_db)
):
    return crud.delete_vehicle(db, vehicle_id)


# Calculate Bill
@router.get("/bill/{days}/{charges}")
def bill(days: int, charges: float):
    return crud.calculate_bill(days, charges)