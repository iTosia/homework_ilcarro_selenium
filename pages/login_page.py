from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

class LoginPage:
    LOGIN_NAV_LINK = (By.CSS_SELECTOR,".navigation-link[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='username'][type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password'][type='password']")
    SUBMIT_LOGIN_BTN = (By.CSS_SELECTOR, "button.btn[type='submit']")
    LOGIN_SUCCESS_BTN = (By.XPATH, "//*[text()='OK']")
    LOG_OUT_BTN = (By.XPATH, "//*[text()='Log out']")

    def __init__(self, driver):
        self.driver = driver

    def open_login_form(self):
        self.driver.find_element(*self.LOGIN_NAV_LINK).click()

    def fill_email(self, email):
        self.driver.find_element(*self.EMAIL_INPUT).clear()
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)

    def fill_password(self, password):
        self.driver.find_element(*self.PASSWORD_INPUT).clear()
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)

    def submit_login(self):
        self.driver.find_element(*self.SUBMIT_LOGIN_BTN).click()

    def success_login(self):
        self.driver.find_element(*self.LOGIN_SUCCESS_BTN).click()

    def is_logged(self):
        try:
            self.driver.find_element(*self.LOG_OUT_BTN)
            return True
        except NoSuchElementException:
            return False
