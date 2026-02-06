import pytest
from utils.driver_factory import get_driver
from pages.login_page import LoginPage

def test_valid_login(driver):
    login = LoginPage(driver)
    login.open("https://automation.credence.in/login")
    login.login("Credencetest@test.com", "Credence@123")

    # assertion example
    assert "CredKart" in driver.title
