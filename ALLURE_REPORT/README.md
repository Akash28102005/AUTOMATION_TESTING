# Selenium Automation Testing with Pytest and Allure Reports

## Project Description

This project focuses on automating the testing of the SauceDemo website using Python, Selenium WebDriver, and Pytest.

The test data is maintained in an Excel file and used to perform data-driven testing. Allure Reports is used to generate detailed HTML reports of the test execution results.

### Features

- Automated login testing (Valid and Invalid Login).
- Customer checkout testing.
- Excel-based data-driven testing using OpenPyXL.
- Page Object Model (POM) implementation.
- Automated test execution using Pytest.
- Detailed HTML test reports using Allure.

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Allure Reports
- OpenPyXL
- Google Chrome
- Microsoft Excel

## Project Structure

```text
Selenium-Allure-Testing/
│
├── test_allure.py
├── test_data.xlsx
├── allure-results/
├── allure-report/
└── README.md
```

## Installation and Setup

### 1. Install Required Python Libraries

Open the terminal and execute the following commands:

```bash
pip install selenium
pip install pytest
pip install openpyxl
pip install allure-pytest
```

Or install all dependencies together:

```bash
pip install selenium pytest openpyxl allure-pytest
```

### 2. Install Allure Command-Line Tool

Install Allure CLI and verify the installation:

```bash
allure --version
```

Make sure Allure is added to the system PATH.

## Test Data

The Excel file `test_data.xlsx` contains two worksheets.

**Sheet 1: user_name**

Contains usernames and passwords for login testing.

| Username | Password |
|---|---|
| standard_user | secret_sauce |
| locked_out_user | secret_sauce |

**Sheet 2: customers**

Contains customer information for checkout testing.

| Firstname | Lastname | Postalcode |
|---|---|---|
| John | Smith | 641001 |
| David | Kumar | 641002 |

The test script automatically reads the data from Excel and executes the test cases.

## How to Run the Test Cases

### Step 1: Run the Test Cases

Execute the following command to run all test cases:

```bash
pytest -v -s --alluredir=allure-results
```

**Command Explanation:**

- `pytest` – Executes the test cases.
- `-v` – Displays detailed test execution information.
- `-s` – Displays print statements in the terminal.
- `--alluredir=allure-results` – Stores test execution results in the allure-results folder.

### Step 2: Generate the HTML Report

After executing the test cases, generate the Allure HTML report:

```bash
allure generate allure-results -o allure-report --clean
```

**Command Explanation:**

- `allure generate` – Generates the HTML report.
- `allure-results` – Reads the test execution results.
- `-o allure-report` – Saves the report in the allure-report folder.
- `--clean` – Removes the previous report before generating a new one.

### Step 3: Open the HTML Report

Execute the following command:

```bash
allure open allure-report
```

This opens the generated HTML report in the default web browser.

## Additional Commands

### 1. Install Allure Pytest Plugin

```bash
pip install allure-pytest
```

### 2. Run a Specific Test File

```bash
pytest -v test_allure.py --alluredir=allure-results
```

### 3. Run All Test Cases with Detailed Output

```bash
pytest -v -s --alluredir=allure-results
```

### 4. Generate and Automatically Open the Report

```bash
allure serve allure-results
```

This command generates a temporary Allure report and automatically opens it in the browser.

## Test Execution Flow

1. Read login and customer test data from Excel.
2. Execute login test cases.
3. Execute customer checkout test cases.
4. Store test execution results in the `allure-results` folder.
5. Generate the HTML report.
6. Open and analyze the report in the browser.

## Allure Reporting

Allure Reports provides detailed information about test execution, including:

- Total number of test cases.
- Passed test cases.
- Failed test cases.
- Test execution status.
- Test execution duration.
- Feature-wise and story-wise test results.

## Conclusion

This project demonstrates web automation testing using Selenium WebDriver and Pytest with Excel-based data-driven testing. The Page Object Model approach is used to organize reusable methods, while Allure Reports provides detailed HTML reports for analyzing test execution results.
