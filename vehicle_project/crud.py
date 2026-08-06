from sqlalchemy.orm import Session
import models


def create_vehicle(db: Session, vehicle):
    db_vehicle = models.Vehicle(**vehicle.dict())

    db.add(db_vehicle)
    db.commit()
    db.refresh(db_vehicle)

    return db_vehicle


def get_vehicles(db: Session):
    return db.query(models.Vehicle).all()


def delete_vehicle(db: Session, vehicle_id: int):
    vehicle = (
        db.query(models.Vehicle)
        .filter(models.Vehicle.id == vehicle_id)
        .first()
    )

    if vehicle:
        db.delete(vehicle)
        db.commit()

    return vehicle


def calculate_bill(days: int, charges: float):
    amount = days * charges

    discount = amount * 0.10 if amount > 500000 else 0

    final_amount = amount - discount

    return {
        "Total Bill": amount,
        "Discount": discount,
        "Final Amount": final_amount
    }