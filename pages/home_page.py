from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:
    # login button locator
    LOGIN_BUTTON = (By.XPATH, "(//button[@id='login-btn'])")
    SIGNUP_BUTTON = (By.XPATH, "(//button[contains(text(),'Sign up')])[1]")
    COURSES = (By.XPATH, "//p[normalize-space()='Courses']")
    LIVE_CLASSES = (By.XPATH, "//p[normalize-space()='LIVE Classes']")
    PRACTICE = (By.XPATH, "//p[normalize-space()='Practice']")
    DOBBY_ASSISTANT = (By.CSS_SELECTOR, "#zs_fl_chat")
    PROFILE_ICON = (By.CSS_SELECTOR, "img[alt='Profile']")
    SIGNOUT_BUTTON = (By.CSS_SELECTOR, "#signout")
    def __init__(self,driver):
        self.driver = driver
        self.url = "https://www.guvi.in/"

    def open_homepage(self):
        self.driver.get(self.url)
    def is_login_button_displayed(self):
        return self.driver.find_element(*self.LOGIN_BUTTON).is_displayed()
    def click_login_button(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()
    def is_signup_button_displayed(self):
        return self.driver.find_element(*self.SIGNUP_BUTTON).is_displayed()
    def click_signup_button(self):
        self.driver.find_element(*self.SIGNUP_BUTTON).click()
        self.driver.implicitly_wait(5)

    def are_menu_items_displayed(self):
        courses = self.driver.find_element(*self.COURSES).is_displayed()
        live_classes = self.driver.find_element(*self.LIVE_CLASSES).is_displayed()
        practice = self.driver.find_element(*self.PRACTICE).is_displayed()

        return courses and live_classes and practice

    def is_dobby_displayed(self):
        self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

        dobby = WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located(self.DOBBY_ASSISTANT)
        )

        return dobby.is_displayed()
    def click_profile_icon(self):
        self.driver.find_element(*self.PROFILE_ICON).click()

    def is_profile_icon_clickable(self):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.PROFILE_ICON)
        )
    def is_signout_button_displayed(self):
        return self.driver.find_element(*self.SIGNOUT_BUTTON).is_displayed()
    def click_signout_button(self):
        self.driver.find_element(*self.SIGNOUT_BUTTON).click()











