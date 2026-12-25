import logging
import random
import string
from faker import Faker

from pages.add_car_page import AddCarPage
from pages.login_page import LoginPage
from models.car import Car

logger = logging.getLogger(__name__)

VALID_EMAIL = "manuel@gmail.com"
VALID_PASSWORD = "Manuel12345$"

fake = Faker()

FUEL_OPTIONS = ["Petrol", "Diesel", "Hybrid", "Electric"]
GEAR_OPTIONS = ["Automatic", "Manual"]
WHEELS_DRIVE_OPTIONS = ["FWD", "RWD", "AWD"]

def test_add_car(driver):
    # Логин на сайт
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()
    login_page.success_login()

    # Открыть страницу добавления авто
    add_car_page = AddCarPage(driver)
    add_car_page.open_add_car_page()

    # Генерация случайного числа для поля "Car registration number"
    random_number = random.randint(1000, 1000000)
    logger.debug(f"Checking the random number: {random_number}")

    car = Car(
        city="Tel Aviv",

        make=fake.lexify(
            text="?" * random.randint(3, 4),
            letters=string.ascii_uppercase
        ),

        model=(
            f"{fake.word().title()} "
            f"{fake.random_int(100, 999)} "
            f"{fake.word().title()} Edition"
        ),

        year=int(fake.year()),

        fuel=random.choice(FUEL_OPTIONS),
        gear=random.choice(GEAR_OPTIONS),
        wheels_drive=random.choice(WHEELS_DRIVE_OPTIONS),

        doors = random.choice([3, 5]),
        seats = random.choice([2, 4]),

        car_class=random.choice(string.ascii_uppercase),

        car_registration_number=str(random_number),

        price=random.randint(500, 10000),

        about=fake.sentence(nb_words=5)
    )

    logger.debug(f"Check the value of city: {car.city}")
    logger.debug(f"Check the value of make: {car.make}")
    logger.debug(f"Check the value of model: {car.model}")
    logger.debug(f"Check the value of year: {car.year}")
    logger.debug(f"Check the value of fuel: {car.fuel}")
    logger.debug(f"Check the value of gear: {car.gear}")
    logger.debug(f"Check the value of wheels_drive: {car.wheels_drive}")
    logger.debug(f"Check the value of doors: {car.doors}")
    logger.debug(f"Check the value of seats: {car.seats}")
    logger.debug(f"Check the value of car_class: {car.car_class}")
    logger.debug(f"Check the value of car_registration_number: {car.car_registration_number}")
    logger.debug(f"Check the value of price: {car.price}")
    logger.debug(f"Check the value of about: {car.about}")

    # Заполнить форму и сделать Submit
    add_car_page.fill_car_form(car)
    add_car_page.submit_add_car()

    # Проверка полей на пустоту и поля 'city' со значением "Tel Aviv"
    assert add_car_page.wait_until_form_cleared(timeout=5), (
        "Car form was not cleared after submission "
        "or city field does not contain 'Tel Aviv'"
    )