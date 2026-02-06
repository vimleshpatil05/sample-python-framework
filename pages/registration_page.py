from selenium.webdriver.common.by import By

class RegistrationPage:
    def __init__(self, driver):
        self.driver = driver

        # Locators
        self.name_input = (By.ID, "name")
        self.email_input = (By.ID, "email")
        self.password_input = (By.ID, "password")
        self.confirm_password_input = (By.ID, "password-confirm")
        self.register_button = (By.XPATH, "//button[@type='submit']")

    def open(self, url):
        self.driver.get(url)

    def register(self, name, email, password):
        self.driver.find_element(*self.name_input).send_keys(name)
        self.driver.find_element(*self.email_input).send_keys(email)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.confirm_password_input).send_keys(password)
        self.driver.find_element(*self.register_button).click()
