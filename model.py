Cars=[
    {
    "car_name":"swift",
    "vehicle number":"MH208040",
    "vehicle price":280000
    }
    ,
    {
    "car_name":"breeza",
    "vehicle number":"MH208040",
    "vehicle price":300000
    }
    ,
    {
    "car_name":"alto",
    "vehicle number":"MH208040",
    "vehicle price":280000
    }
]

Rentals = []



class Vehicle:
    def __init__(self,vehicle_no , vehicle_model , charge_per_day):
        self.vehicle_no=vehicle_no
        self.vehicle_model=vehicle_model
        self.charge_per_day=charge_per_day



class Car(Vehicle):
    def __init__(self,vehicle_no , vehicle_model):
        super().__init__(vehicle_no , vehicle_model ,1500)


class Bike(Vehicle):
    def __init__(self,vehicle_no , vehicle_model):
        super().__init__(vehicle_no , vehicle_model ,500)

        