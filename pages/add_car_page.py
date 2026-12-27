import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class AddCarPage(BasePage):
    LET_CAR_WORK_LINK = (By.CSS_SELECTOR, ".navigation-link[href='/let-car-work']")
    CITY_INPUT = (By.ID, "city")
    MAKE_INPUT = (By.CSS_SELECTOR, "input[name='manufacture']")
    MODEL_INPUT = (By.CSS_SELECTOR, "input[name='model']")
    YEAR_INPUT = (By.CSS_SELECTOR, "input[name='year']")
    FUEL_SELECT = (By.CSS_SELECTOR, "select[name='fuel']")
    GEAR_SELECT = (By.CSS_SELECTOR, "select[name='gear']")
    WHEELS_DRIVE_SELECT = (By.CSS_SELECTOR, "select[name='wheelsDrive']")
    DOORS_INPUT = (By.CSS_SELECTOR, "input[name='doors']")
    SEATS_INPUT = (By.CSS_SELECTOR, "input[name='seats']")
    CAR_CLASS_INPUT = (By.CSS_SELECTOR, "input[name='carClass']")
    CAR_REGISTRATION_NUMBER_INPUT = (By.CSS_SELECTOR, "input[name='serialNumber']")
    PRICE_INPUT = (By.CSS_SELECTOR, "input[name='pricePerDay']")
    ABOUT_TEXTAREA = (By.CSS_SELECTOR, "textarea[name='about']")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    FORM_FIELDS_TO_CHECK = (
        MAKE_INPUT,
        MODEL_INPUT,
        YEAR_INPUT,
        FUEL_SELECT,
        GEAR_SELECT,
        WHEELS_DRIVE_SELECT,
        DOORS_INPUT,
        SEATS_INPUT,
        CAR_CLASS_INPUT,
        CAR_REGISTRATION_NUMBER_INPUT,
        PRICE_INPUT,
        ABOUT_TEXTAREA
    )

    def open_add_car_page(self):
        logger.info(f"Opening add-car form")
        self.click(self.LET_CAR_WORK_LINK)

    def fill_city(self, city):
        logger.info(f"Filling city input: {city}")
        self.fill(self.CITY_INPUT, city)

    def fill_make(self, make):
        logger.info(f"Filling make input: {make}")
        self.fill(self.MAKE_INPUT, make)

    def fill_model(self, model):
        logger.info(f"Filling model input: {model}")
        self.fill(self.MODEL_INPUT, model)

    def fill_year(self, year):
        logger.info(f"Filling year input: {year}")
        self.fill(self.YEAR_INPUT, year)

    def select_fuel(self, fuel):
        logger.info(f"Filling fuel input: {fuel}")
        self.select_option(self.FUEL_SELECT, fuel)

    def select_gear(self, gear):
        logger.info(f"Filling gear input: {gear}")
        self.select_option(self.GEAR_SELECT, gear)

    def select_wheels_drive(self, wheels_drive):
        logger.info(f"Filling wheels drive input: {wheels_drive}")
        self.select_option(self.WHEELS_DRIVE_SELECT, wheels_drive)

    def fill_doors(self, doors):
        logger.info(f"Filling doors input: {doors}")
        self.fill(self.DOORS_INPUT, doors)

    def fill_seats(self, seats):
        logger.info(f"Filling seats input: {seats}")
        self.fill(self.SEATS_INPUT, seats)

    def fill_car_class(self, car_class):
        logger.info(f"Filling car class input: {car_class}")
        self.fill(self.CAR_CLASS_INPUT, car_class)

    def fill_car_registration_number(self, car_registration_number):
        logger.info(f"Filling car registration number input: {car_registration_number}")
        self.fill(self.CAR_REGISTRATION_NUMBER_INPUT, car_registration_number)

    def fill_price(self, price):
        logger.info(f"Filling price input: {price}")
        self.fill(self.PRICE_INPUT, price)

    def fill_about(self, about):
        logger.info(f"Filling about input: {about}")
        self.fill(self.ABOUT_TEXTAREA, about)

    def fill_car_form(self, car):
        self.fill_city(car.city)
        self.fill_make(car.make)
        self.fill_model(car.model)
        self.fill_year(car.year)
        self.select_fuel(car.fuel)
        self.select_gear(car.gear)
        self.select_wheels_drive(car.wheels_drive)
        self.fill_doors(car.doors)
        self.fill_seats(car.seats)
        self.fill_car_class(car.car_class)
        self.fill_car_registration_number(car.car_registration_number)
        self.fill_price(car.price)
        self.fill_about(car.about)

    def submit_add_car(self):
        logger.info(f"Submitting add car")
        self.click(self.SUBMIT_BTN)

    def is_form_cleared(self):
        # The value of the 'city' field remains "Tel Aviv"
        logger.info(f"Checking the city input")
        city_value = self.driver.find_element(
            *self.CITY_INPUT
        ).get_property("value")

        if city_value != "Tel Aviv":
            return False

        # Checking the remaining fields for emptiness
        logger.info(f"Checking other form inputs")
        for locator in self.FORM_FIELDS_TO_CHECK:
            field_value = self.driver.find_element(
                *locator
            ).get_property("value")

            if field_value not in ("", None):
                return False

        return True

    def wait_until_form_cleared(self, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda driver: self.is_form_cleared()
            )
            return True

        except TimeoutException:
            return False