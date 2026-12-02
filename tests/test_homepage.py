import time

from selenium.webdriver.support.wait import WebDriverWait

from pages.Login_Page import LoginPage
from pages.home_page import HomePage


def test_verify_homepage_loads(driver):
    home_page = HomePage(driver)
    home_page.open_homepage()
    expected_url = "https://www.guvi.in/"
    assert driver.current_url == expected_url

def test_verify_homepage_title(driver):
    home_page = HomePage(driver)
    home_page.open_homepage()
    expected_title = "HCL GUVI | Learn to code in your native language"
    assert driver.title == expected_title

def test_verify_login_button(driver):
    home_page = HomePage(driver)

    home_page.open_homepage()

    assert home_page.is_login_button_displayed()

    home_page.click_login_button()

    print("Current URL:", driver.current_url)

def test_verify_signup_button(driver):
    home_page = HomePage(driver)
    home_page.open_homepage()
    assert home_page.is_signup_button_displayed()
    home_page.click_signup_button()
    WebDriverWait(driver,10).until(lambda d: "/register/" in d.current_url)
    print("Signup URL:", driver.current_url)
    assert "/register/" in driver.current_url

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.enter_email("dharshiniravi777@gmail.com")
    login_page.enter_password("Prems@10")
    login_page.click_login_button()
    WebDriverWait(driver, 10).until(lambda d: "/sign-in/" in d.current_url)
    print("Current URL:", driver.current_url)
    #WebDriverWait(driver, 10).until(lambda d: "/sign-in/" in d.current_url)
    assert "/sign-in/" in driver.current_url

def test_invalid_login(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()

    login_page.enter_email("invalid123@gmail.com")
    login_page.enter_password("WrongPassword123")

    login_page.click_login_button()

    error_message = login_page.get_error_message()

    print("Error Message:", error_message)

    assert error_message == "Incorrect Email or Password"

def test_verify_homepage_menu_items(driver):
    home_page = HomePage(driver)

    home_page.open_homepage()

    assert home_page.are_menu_items_displayed()

    print("Courses, LIVE Classes and Practice menus are displayed")



def test_verify_dobby_assistant(driver):
    home_page = HomePage(driver)

    home_page.open_homepage()

    assert home_page.is_dobby_displayed()

    print("Dobby GUVI Assistant is displayed")

def test_profile_icon_is_clickable(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.enter_email("dharshiniravi777@gmail.com")
    login_page.enter_password("Prems@10")
    login_page.click_login_button()

    home_page = HomePage(driver)
    time.sleep(10)

    assert home_page.is_profile_icon_clickable()
    print("Profile image is clickable")
    home_page.click_profile_icon()
    time.sleep(5)
    print("Profile image is clicked")

def test_verify_signout_button(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.enter_email("dharshiniravi777@gmail.com")
    login_page.enter_password("Prems@10")
    WebDriverWait(driver,10).until(lambda d:login_page.click_login_button)
    login_page.click_login_button()

    home_page = HomePage(driver)
    time.sleep(10)

    assert home_page.is_profile_icon_clickable()
    print("Profile image is clickable")
    home_page.click_profile_icon()
    WebDriverWait(driver,10).until(lambda d:home_page.is_signout_button_displayed())
    print("Profile image is clicked")

    assert home_page.is_signout_button_displayed()
    print("signout button is displayed")
    #time.sleep(5)
    home_page.click_signout_button()
    #time.sleep(5)
    print("signout button is clicked")
    WebDriverWait(driver,10).until(lambda d: "/courses/" in d.current_url)
    print("Signout URL:", driver.current_url)
    assert "/courses/" in driver.current_url









