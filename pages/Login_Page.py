from selenium.webdriver.common.by import By


class LoginPage:
    EMAIL_FIELD = (By.CSS_SELECTOR,"#email")
    PASSWORD_FIELD = (By.CSS_SELECTOR,"input[type='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR,"#login-btn")
    ERROR_MESSAGE = (By.CSS_SELECTOR,".invalid-feedback")

    def __init__(self, driver):
        self.driver = driver
    def open_login_page(self):
        self.driver.get("https://www.guvi.in/sign-in/")
    def enter_email(self,email):
        self.driver.find_element(*self.EMAIL_FIELD).send_keys(email)
    def enter_password(self,password):
        self.driver.find_element(*self.PASSWORD_FIELD).send_keys(password)
    def click_login_button(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()
    def get_error_message(self):
        return self.driver.find_element(*self.ERROR_MESSAGE).text

