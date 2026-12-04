GUVI EdTech Automation – Test Case Documentation

1. Project Overview

This document describes the test cases implemented in the GUVI EdTech Automation project using Selenium WebDriver, Python, Pytest, and the Page Object Model (POM).

2. Test Case Details

TC01 – Verify Homepage Loads

- Test Method: "test_verify_homepage_loads"
- Use Case: Verify that users can access the GUVI website successfully.
- Steps:
  1. Launch the selected browser.
  2. Navigate to "https://www.guvi.in/".
  3. Verify that the homepage loads.
- Expected Result: GUVI homepage should load successfully.
- Actual Result: Homepage loaded successfully.
- Status: PASS

TC02 – Verify Homepage Title

- Test Method: "test_verify_homepage_title"
- Use Case: Verify that the correct website title is displayed.
- Steps:
  1. Navigate to the GUVI homepage.
  2. Retrieve the page title.
  3. Compare it with the expected title.
- Expected Result: Page title should be "GUVI | Learn to code in your native language".
- Actual Result: Expected page title was displayed.
- Status: PASS

TC03 – Verify Login Button

- Test Method: "test_verify_login_button"
- Use Case: Verify that users can access the login page.
- Steps:
  1. Open the GUVI homepage.
  2. Locate the Login button.
  3. Verify that it is visible and clickable.
- Expected Result: Login button should be visible and clickable.
- Actual Result: Login button was visible and clickable.
- Status: PASS

TC04 – Verify Signup Button

- Test Method: "test_verify_signup_button"
- Use Case: Verify that new users can access the registration page.
- Steps:
  1. Open the GUVI homepage.
  2. Locate the Signup button.
  3. Verify that it is visible and clickable.
  4. Verify navigation to the registration page.
- Expected Result: Signup button should be visible and clickable, and the registration page should open.
- Actual Result: Signup button worked and the registration page opened.
- Status: PASS

TC05 – Verify Valid Login

- Test Method: "test_valid_login"
- Use Case: Verify that registered users can log in using valid credentials.
- Steps:
  1. Open the GUVI login page.
  2. Enter valid login credentials.
  3. Click the Login button.
  4. Verify successful login.
- Expected Result: User should be able to log in successfully.
- Actual Result: Login was successful.
- Status: PASS

TC06 – Verify Invalid Login

- Test Method: "test_invalid_login"
- Use Case: Verify that the application handles invalid login credentials correctly.
- Steps:
  1. Open the GUVI login page.
  2. Enter invalid login credentials.
  3. Click the Login button.
  4. Verify the displayed error message.
- Expected Result: Application should display an appropriate error message.
- Actual Result: "Incorrect Email or Password" message was displayed.
- Status: PASS

TC07 – Verify Homepage Menu Items

- Test Method: "test_verify_homepage_menu_items"
- Use Case: Verify that users can access the main navigation menu items.
- Steps:
  1. Open the GUVI homepage.
  2. Locate Courses, LIVE Classes, and Practice.
  3. Verify that the menu items are visible.
- Expected Result: All specified menu items should be visible.
- Actual Result: Courses, LIVE Classes, and Practice were visible.
- Status: PASS

TC08 – Verify Dobby Assistant

- Test Method: "test_verify_dobby_assistant"
- Use Case: Verify the visibility of the GUVI Dobby assistant.
- Steps:
  1. Open the GUVI homepage.
  2. Scroll to the relevant page section.
  3. Locate the Dobby assistant.
  4. Verify its visibility.
- Expected Result: Dobby assistant should be visible.
- Actual Result: Dobby assistant was visible.
- Status: PASS

TC09 – Verify Profile Icon

- Test Method: "test_profile_icon_is_clickable"
- Use Case: Verify that users can access the profile menu.
- Steps:
  1. Open the GUVI website.
  2. Locate the profile icon.
  3. Verify that it is clickable.
- Expected Result: Profile icon should be clickable.
- Actual Result: Profile icon was clickable.
- Status: PASS

TC10 – Verify Signout

- Test Method: "test_verify_signout_button"
- Use Case: Verify that users can sign out of their account.
- Steps:
  1. Access the profile menu.
  2. Locate the Signout option.
  3. Click Signout.
  4. Verify the resulting page.
- Expected Result: User should be signed out successfully.
- Actual Result: Signout completed and the browser navigated to the GUVI courses page.
- Status: PASS

3. Implementation and Use Case Mapping

Implementation| Use Case
Page Object Model (POM)| Separates page locators and actions from test cases, improving code reusability.
Pytest Fixtures| Initializes the browser and closes it after test execution.
Explicit Waits| Waits for elements to become available before interacting with them.
Cross-Browser Testing| Executes test cases using Chrome, Firefox, and Edge.
Logging| Records test execution details and errors in the automation log.
Exception Handling| Helps capture and log browser execution errors.
Failure Screenshot Capture| Saves a screenshot when a test fails during execution.
Pytest HTML Report| Generates an HTML report containing test execution results.

4. Test Execution Summary

The test suite was previously executed successfully using:

- Chrome
- Firefox
- Microsoft Edge

The final test execution results should be updated here after running the complete test suite again.

5. Failure Screenshot Location

Failure screenshots are saved in:

"reports/screenshots/"

Screenshot capture is implemented using the Pytest "pytest_runtest_makereport" hook in "tests/conftest.py".

Implementation                File               Use case

POM                    pages/home_page.py        Reuses homepage locators and actions.
Browser Fixture        tests/conftest.py         Opens and closes the browser
Screenshot Hook        tests/conftest.py         Captures screenshots for failed tests.
Logging                utils/logger.py           Maintains execution logs.
Test Cases             tests/test_homepage.py    Validates GUVI website functionality.

