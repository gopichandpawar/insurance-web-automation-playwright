Insurance Automation Testing Framework using Playwright & Python
Project Overview
This project is an end-to-end automation testing framework developed for an Insurance Web Application using Playwright, Pytest, and Python.

The framework follows the Page Object Model (POM) design pattern for better maintainability, scalability, and reusability.

Tech Stack
Python
Playwright
Pytest
Pytest HTML Reports
Page Object Model (POM)
Git & GitHub
Project Modules
Vehicle Module
Vehicle Selection
Registration Number Validation
Make Selection
Model Selection
Fuel Type Selection
Quote Module
Third Party Plan Selection
Quote Verification
Plan Details Verification
Proposal Module
Customer Details Entry
Email Validation
Mobile Number Validation
Age Validation
Declaration Acceptance
Policy Module
Payment Details Entry
Card Number Validation
CVV Validation
Expiry Date Validation
Policy Purchase Flow
Project Structure
insurance-playwright-automation-framework
│
├── tests
├── pages
├── reports
├── screenshots
├── test_data
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
Installation
Clone the repository:

git clone <repository-url>
Navigate to project directory:

cd insurance-playwright-automation-framework
Create Virtual Environment:

python -m venv .venv
Activate Virtual Environment:

.venv\Scripts\activate
Install Dependencies:

pip install -r requirements.txt
Install Playwright Browsers:

playwright install
Run Test Cases
Run all test cases:

pytest
Run specific test:

pytest tests/test_payment_flow.py
Generate HTML Report:

pytest --html=reports/report.html --self-contained-html
Reporting
HTML Test Reports are generated inside the reports folder.

reports/
└── report.html
Key Features
End-to-End Test Automation
Page Object Model Framework
HTML Reporting
Reusable Components
Scalable Framework Design
Cross Browser Support
Easy Maintenance
Author
Name: Your Name

Role: QA Automation Engineer

Skills:

Manual Testing
Selenium
Playwright
Python
Pytest
API Testing
SQL
Git & GitHub
Status
Project Completed ✅

Automation Framework using Playwright and Pytest.