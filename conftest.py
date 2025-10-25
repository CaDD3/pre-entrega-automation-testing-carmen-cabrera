import pytest
from selenium import webdriver
from utils.utils import login

@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()
    
@pytest.fixture
def login_in_driver(driver):
    login(driver)
    return driver
    