# SauceDemo Data-Driven Testing Using Selenium and Python

## Project Overview

This project implements **Data-Driven Testing (DDT)** on the SauceDemo e-commerce website using Python and Selenium WebDriver.

The test data is maintained in an Excel workbook, and Python reads the data using the OpenPyXL library. The same automation script executes multiple test scenarios using different login credentials and customer details without manually changing the code.

## Technologies Used

- Python
- Selenium WebDriver
- OpenPyXL
- Chrome Browser
- Excel

## Project Structure

```text
SAUCEDEMO_DDT/
│
├── SAUCEDEMO_DDT.py
│
├── LOGIN,CUSTOMER_DETAILS.xlsx
│
└── README.md
```

## Excel Test Data

The Excel workbook contains two sheets.

### Sheet 1: Login

Contains 10 login test scenarios.

- 5 valid username and password combinations.
- 5 invalid username and password combinations.
- Expected results are maintained in Excel.

| Test Type | Username | Password | Expected Result |
|---|---|---|---|
| Valid | standard_user | secret_sauce | Success |
| Valid | problem_user | secret_sauce | Success |
| Valid | performance_glitch_user | secret_sauce | Success |
| Valid | error_user | secret_sauce | Success |
| Valid | visual_user | secret_sauce | Success |
| Invalid | invalid_user1 | wrong_password1 | Failure |
| Invalid | invalid_user2 | wrong_password2 | Failure |
| Invalid | wrong_username | secret_sauce | Failure |
| Invalid | standard_user | wrong_password | Failure |
| Invalid | Blank | secret_sauce | Failure |

### Sheet 2: Customer

Contains 10 customer records used for checkout testing.

The following information is maintained for each customer:

- First Name
- Last Name
- Postal Code

The automation script reads each customer record and uses it to complete the checkout process.

## Test Scenarios

### 1. Login Data-Driven Testing

The automation script reads login credentials from the Login sheet.

**Test steps:**

1. Open the SauceDemo website.
2. Read username and password from Excel.
3. Enter the login credentials.
4. Click the Login button.
5. Verify successful login for valid credentials.
6. Verify the error message for invalid credentials.
7. Close the browser.
8. Repeat the process for all 10 records.

### 2. Customer Checkout Data-Driven Testing

The automation script reads customer details from the Customer sheet.

**Test steps:**

1. Open the SauceDemo website.
2. Login using valid credentials.
3. Add Sauce Labs Backpack to the cart.
4. Open the shopping cart.
5. Click the Checkout button.
6. Read customer details from Excel.
7. Enter first name, last name, and postal code.
8. Continue to the checkout overview.
9. Finish the order.
10. Verify the order confirmation message.
11. Close the browser.
12. Repeat for all 10 customer records.

## Installation and Setup

### Step 1: Install Python

Check whether Python is installed:

```bash
python --version
```

### Step 2: Install Required Libraries

Install Selenium:

```bash
pip install selenium
```

Install OpenPyXL:

```bash
pip install openpyxl
```

### Step 3: Configure the Excel File

Keep the Excel workbook and Python script in the same project folder.

**Important:** The Python code currently loads:

```python
workbook = load_workbook("SauceDemo_DDT_TestData.xlsx")
```

If you are using the uploaded workbook named `LOGIN,CUSTOMER_DETAILS.xlsx`, change that line to:

```python
workbook = load_workbook("LOGIN,CUSTOMER_DETAILS.xlsx")
```

Make sure the sheet names remain `Login` and `Customer`.

## Execution

Open the terminal in the project directory and execute:

```bash
python SAUCEDEMO_DDT.py
```

The browser will automatically open and execute the login and checkout test scenarios using the Excel data.

## Expected Results

The execution should verify:

- Successful login with valid credentials.
- Rejection of invalid login credentials.
- Successful addition of products to the shopping cart.
- Successful entry of customer checkout details.
- Successful completion of the checkout process.
- Display of the order confirmation message.

Expected confirmation message:

```text
Thank you for your order!
```

## Concepts Learned

Through this project, I gained practical experience in:

- Selenium WebDriver automation.
- Data-Driven Testing (DDT).
- Reading Excel data using OpenPyXL.
- Automating multiple login scenarios.
- Testing valid and invalid credentials.
- Automating end-to-end checkout workflows.
- Using explicit waits in Selenium.
- Verifying application behavior through expected results.

## Author

**Akash K**
