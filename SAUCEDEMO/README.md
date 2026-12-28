# SauceDemo Automation Testing Using Selenium

## Project Overview

This project automates the testing of the [SauceDemo](https://www.saucedemo.com/) e-commerce website using **Python, Selenium WebDriver, and Pytest**.

The project demonstrates three different approaches to Selenium automation testing:

1. Selenium using Python without POM.
2. Selenium using Page Object Model (POM).
3. Selenium using Pytest with Page Object Model (POM).

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Chrome Browser
- WebDriverWait (Explicit Wait)

## Project Structure

```text
SAUCEDEMO_TESTING/
│
├── SAUCEDEMO_USING_SELENIUM.py
├── SAUCEDEMO_USING_POM.py
├── SAUCEDEMO_USING_PYTEST.py
│
└── README.md
```

## Test Scenario

The automation scripts perform the following end-to-end testing workflow:

1. Open the SauceDemo website.
2. Enter valid login credentials.
3. Verify successful login.
4. Add the Sauce Labs Backpack product to the cart.
5. Verify the cart item count.
6. Open the shopping cart.
7. Proceed to checkout.
8. Enter customer information.
9. Continue to the checkout overview.
10. Finish the order.
11. Verify the order confirmation message.
12. Navigate back to the home page.
13. Logout from the application.

## Test Credentials

| Field | Value |
|---|---|
| Website | https://www.saucedemo.com/ |
| Username | standard_user |
| Password | secret_sauce |

## Installation and Setup

### 1. Install Python

Make sure Python is installed on your system.

Check the Python version:

```bash
python --version
```

### 2. Install Required Libraries

Install Selenium:

```bash
pip install selenium
```

Install Pytest:

```bash
pip install pytest
```

## Testing Approaches

### 1. Selenium Without POM

**File:** `SAUCEDEMO_USING_SELENIUM.py`

In this approach, Selenium commands are written directly in the Python script without using classes or the Page Object Model.

**Features:**
- Direct interaction with web elements.
- Uses Selenium WebDriver.
- Uses explicit waits.
- Performs the complete checkout workflow.

**Execution:**

```bash
python SAUCEDEMO_USING_SELENIUM.py
```

### 2. Selenium Using POM

**File:** `SAUCEDEMO_USING_POM.py`

In this approach, the Page Object Model (POM) design pattern is implemented using a Python class and methods.

Each application operation is organized into separate methods, making the code easier to understand, reuse, and maintain.

**Features:**
- Uses a class to organize the automation code.
- Separates application actions into methods.
- Uses `self.driver` to access the WebDriver.
- Improves code reusability and readability.

**Execution:**

```bash
python SAUCEDEMO_USING_POM.py
```

### 3. Selenium Using Pytest + POM

**File:** `SAUCEDEMO_USING_PYTEST.py`

This approach combines the Page Object Model with the Pytest testing framework.

The POM class handles the application interactions, while Pytest manages test execution and browser setup using fixtures.

**Features:**
- Uses the Page Object Model.
- Uses Pytest fixtures for browser setup and teardown.
- Uses assertions to verify expected results.
- Automatically closes the browser after test execution.
- Executes the complete checkout workflow as an end-to-end test.

**Execution:**

```bash
pytest -v -s SAUCEDEMO_USING_PYTEST.py
```

## Expected Result

After successful execution:

- Login should be successful.
- The selected product should be added to the cart.
- Checkout should be completed successfully.
- The order confirmation message should be displayed:

```text
Thank you for your order!
```

- The user should be logged out successfully.

## Learning Outcomes

Through this project, I learned:

- Automating web applications using Selenium WebDriver.
- Locating and interacting with web elements.
- Implementing explicit waits.
- Understanding the Page Object Model (POM).
- Writing automated test cases using Pytest.
- Using assertions to validate application behavior.
- Performing end-to-end functional testing.

## Author

**Akash K**

