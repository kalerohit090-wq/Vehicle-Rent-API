from pydantic import BaseModel

class RentalRequest(BaseModel):
    vehicle_type: str
    vehicle_no: str
    vehicle_model: str
    days: int


class VehicleDetails(BaseModel):
    car_name:str
    vehicle_number:str
    vehicle_price:int

    