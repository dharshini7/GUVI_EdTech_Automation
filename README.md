
dharshini ravi777 <dharshiniravi777@gmail.com>
12:45 AM (0 minutes ago)
to me

GUVI EdTech Website Automation Testing

Project Overview

This project focuses on automating the testing of the GUVI EdTech website using Selenium with Python and Pytest.

The framework follows the Page Object Model (POM) design pattern to maintain reusable, readable, and organized test scripts.

Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Pytest-HTML
- Page Object Model (POM)
- Logging
- PyCharm
- Git and GitHub

Project Structure

GUVI_EdTech_Automation/
│
├── pages/
│   --- home_page.py
│   --- login_page.py
│
├── tests/
│   --- conftest.py
│   --- test_homepage.py
│
├── utils/
│   ---logger.py
│
├── reports/
│   --- automation.log
│   --- pytest_report.html
│
--- browser_test.py
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore

Test Cases Covered

The project includes 10 automated test cases:

1. Verify that the GUVI homepage loads successfully.
2. Verify the homepage title.
3. Verify the Login button.
4. Verify the Sign-Up button.
5. Verify valid user login.
6. Verify invalid user login and error message.
7. Verify homepage menu items (Courses, LIVE Classes, Practice).
8. Verify Dobby GUVI Assistant visibility.
9. Verify profile icon clickability.
10. Verify the Sign Out button and logout functionality.

Framework Features

- Page Object Model (POM) implementation.
- Reusable page classes and methods.
- Pytest fixtures for browser setup and teardown.
- Cross-browser testing.
- Explicit waits using WebDriverWait.
- Exception handling.
- Execution logging for passed and failed tests.
- HTML test report generation.

Supported Browsers

The test framework supports:

- Google Chrome
- Mozilla Firefox
- Microsoft Edge

All 10 test cases have been executed successfully in these three browsers.

Note: Safari testing is not performed because the project is developed and executed on Windows.

Installation and Setup

1. Clone the repository

git clone https://github.com/dharshini7/GUVI_EdTech_Automation.git

2. Navigate to the project folder

cd GUVI_EdTech_Automation

3. Install dependencies

pip install -r requirements.txt

Execution Commands

Run tests in Chrome

python -m pytest -s tests/test_homepage.py --browser=chrome

Run tests in Firefox

python -m pytest -s tests/test_homepage.py --browser=firefox

Run tests in Microsoft Edge

python -m pytest -s tests/test_homepage.py --browser=edge

Generate HTML Test Report

Run the following command:

python -m pytest -s tests/test_homepage.py --html=reports/pytest_report.html --self-contained-html

The HTML report will be generated inside the "reports" folder.

Open "pytest_report.html" in a browser to view the test execution results.

Logging

The framework uses Python's logging module to record test execution details.

Log file location:

reports/automation.log

The log records browser execution details and individual test results, including PASSED, FAILED, and SKIPPED tests.

Project Status

- 10 test cases implemented.
- Chrome testing completed successfully.
- Firefox testing completed successfully.
- Edge testing completed successfully.
- HTML report generated successfully.
- Execution logging implemented.
[View guvi automaton test report]
- https://drive.google.com/file/d/1wwZRZG8m05n0lLMDqKxYncJjn3Ud_mJh/view?usp=sharing

Author

Dharshini




