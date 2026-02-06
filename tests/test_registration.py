import pytest
from pages.registration_page import RegistrationPage

def test_user_registration(driver):
    reg = RegistrationPage(driver)

    reg.open("https://automation.credence.in/register")

    # Use unique email so registration does not fail
    unique_email = f"testuser_{driver.session_id}@test.com"

    reg.register(
        name="Test User",
        email=unique_email,
        password="Credence@123"
    )

    # Assertion after registration
    assert "CredKart" in driver.title or "Dashboard" in driver.title
