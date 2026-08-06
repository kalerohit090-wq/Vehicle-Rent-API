from fastapi import APIRouter , HTTPException , status
from crud import generate_bill ,create_car , cancel_rental
from schemas import RentalRequest ,VehicleDetails
from model import Cars

router=APIRouter(prefix="/vehicle",tags=["Vehicle Rental"])


@router.post("/cars")
def add_car(car :VehicleDetails):
    new_car=create_car(car)

    if new_car is None:
        raise HTTPException(status_code=404,detail="already exixting this car")
    
    return {
        "message":"car added successfully",
        "new car":new_car
    }
    
    
 

@router.post("/rent")
def rent_vehicle(Vehicle :RentalRequest):

    bill = generate_bill(Vehicle)

    if bill is None:
        raise HTTPException(status_code=404,detail="data not found")
    
    return {
        "message":"bill generated successfully",
        "vehicle bill": bill
    }







@router.delete("/cancel/{vehicle_no}")
def cancel_vehicle(vehicle_no: str):
    cancelled = cancel_rental(vehicle_no)

    if cancelled is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rental not found"
        )

    return {
        "message": "Vehicle rental cancelled successfully",
        "cancelled_vehicle": cancelled
    }






@router.get("/welcome")

def display():
    return {
        "message":"car list",
        "cars":Cars
    }