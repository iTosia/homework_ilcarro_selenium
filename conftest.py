import logging
import pytest
from selenium import webdriver
from utils.logger_config import configure_logger

configure_logger()
logger = logging.getLogger(__name__)

@pytest.fixture
def driver():
    logger.info(f"Start driver")
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://icarro-v1.netlify.app/search?page=0&size=10")
    yield driver
    logger.info(f"End driver")
    driver.quit()