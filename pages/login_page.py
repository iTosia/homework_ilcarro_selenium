from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage

class LoginPage(BasePage):
    LOGIN_NAV_LINK = (By.CSS_SELECTOR,".navigation-link[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='username'][type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password'][type='password']")
    SUBMIT_LOGIN_BTN = (By.CSS_SELECTOR, "button.btn[type='submit']")
    LOGIN_SUCCESS_BTN = (By.XPATH, "//*[text()='OK']")
    LOG_OUT_BTN = (By.XPATH, "//*[text()='Log out']")

    def open_login_form(self):
        self.click(self.LOGIN_NAV_LINK)

    def fill_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def submit_login(self):
        self.click(self.SUBMIT_LOGIN_BTN)

    def success_login(self):
        self.click(self.LOGIN_SUCCESS_BTN)

    def is_logged(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.LOG_OUT_BTN)
            )
            return True
        except TimeoutError:
            return False
