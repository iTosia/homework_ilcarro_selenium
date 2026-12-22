from dataclasses import dataclass

@dataclass
class Car:
    city: str
    make: str
    model: str
    year: int
    fuel: str
    gear: str
    wheels_drive: str
    doors: int
    seats: int
    car_class: str
    car_registration_number: str
    price: int
    about: str