from model import Car , Bike
from model import Cars , Rentals
from schemas import VehicleDetails




def get():
    return Cars

def generate_bill(vehicle_data):

    if vehicle_data.vehicle_type.lower()=="car":
        vehicle=Car(vehicle_data.vehicle_no,vehicle_data.vehicle_model)

    elif vehicle_data.vehicle_type.lower=="bike":
        vehicle=Bike(vehicle_data.vehicle_no , vehicle_data.vehicle_model)

    else:
        return None
    

    total =vehicle.charge_per_day *vehicle_data.days


    if total > 5000:
        discount = total * 0.10

    else:
        discount=0


    amount=total -discount

    gst = amount *0.15

    final=amount+gst


    Rentals.append(vehicle_data.model_dump())

    return {
        "vehicle number":vehicle.vehicle_no,
        "vehicle model":vehicle.vehicle_model,
        "vehicle charges":vehicle.charge_per_day,
        "days":vehicle_data.days,
        "total":total,
        "discount":discount,
        "gst":gst,
        "final price":final
    }





def cancel_rental(vehicle_no: str):
    for rental in Rentals:
        if rental["vehicle_no"] == vehicle_no:
            Rentals.remove(rental)
            return rental

    return None








def create_car(car :VehicleDetails):
    for c in Cars:
        if c["car_name"]==car.car_name:
            return None
            
        
    new_car = {
        "car_name": car.car_name,
        "vehicle number": car.vehicle_number,
        "vehicle price": car.vehicle_price
    }

    Cars.append(new_car)

    return new_car


