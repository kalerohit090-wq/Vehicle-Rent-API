from pydantic import BaseModel


class VehicleCreate(BaseModel):
    vehicle_no: str
    model: str
    vehicle_type: str
    days: int
    charges_per_day: float


class VehicleResponse(VehicleCreate):
    id: int

    class Config:
        from_attributes = True