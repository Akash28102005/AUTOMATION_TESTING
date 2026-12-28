# API Testing Using Python, POM and Pytest

## Project Description

This project demonstrates API testing using three different approaches in Python:

1. API Testing using Python (Requests Library).
2. API Testing using POM (Page Object Model).
3. API Testing using Pytest with POM.

The project uses the JSONPlaceholder API to perform different HTTP operations such as GET, POST, PUT, PATCH, and DELETE.

The main objective is to understand how API requests are sent, how responses are received, and how API testing can be organized using classes, functions, and the Pytest framework.

## Project Structure

```text
API_TESTING/
│
├── API_TESTING_USING_SELENIUM.py
│
├── API_TESTING_USING_POM.py
│
├── API_TESTING_USING_PYTEST.py
│
└── README.md
```

## Technologies Used

- Python
- Requests Library
- Pytest
- REST API
- JSON
- HTTP Methods

## Installation and Setup

### Step 1: Install Python

Make sure Python is installed on your system.

Check the Python version:

```bash
python --version
```

### Step 2: Install Required Libraries

Open the terminal inside the `API_TESTING` folder and execute:

```bash
pip install requests
```

For Pytest:

```bash
pip install pytest
```

Or install both libraries together:

```bash
pip install requests pytest
```

---

# 1. API Testing Using Python

**File Name:** `API_TESTING_USING_SELENIUM.py`

### Description

This file demonstrates basic API testing using Python and the Requests library without using classes or the Pytest framework.

It directly sends HTTP requests to the API and displays the response status codes and JSON data.

### HTTP Methods Implemented

- GET – Retrieves an existing record.
- POST – Creates a new record.
- PUT – Updates the complete record.
- PATCH – Updates a specific field.
- DELETE – Deletes a record.

### How to Run

Open the terminal inside the `API_TESTING` folder and execute:

```bash
python API_TESTING_USING_SELENIUM.py
```

The program sends the API requests and displays the response status codes and response data in the terminal.

---

# 2. API Testing Using POM

**File Name:** `API_TESTING_USING_POM.py`

### Description

This file demonstrates API testing using the Page Object Model (POM) approach.

A class is created to organize all API operations into separate reusable functions.

The API methods are called using an object of the class.

### Concepts Used

- Class and Objects.
- Constructor (`__init__()`).
- Functions and Methods.
- Requests Library.
- Assertions.
- Code Reusability.

### HTTP Methods Implemented

- GET
- POST
- PUT
- PATCH
- DELETE

### How to Run

Execute the following command:

```bash
python API_TESTING_USING_POM.py
```

The program creates an object of the API class and calls the respective methods to perform API testing.

---

# 3. API Testing Using Pytest

**File Name:** `API_TESTING_USING_PYTEST.py`

### Description

This file demonstrates API testing using the Pytest framework along with the Page Object Model approach.

The API operations are organized inside a class, while separate Pytest test functions are created to execute and validate each API operation.

Pytest automatically identifies the test functions and displays their execution results.

### Concepts Used

- Pytest Framework.
- Page Object Model.
- Class and Objects.
- Test Functions.
- Assertions.
- Automated Test Execution.
- Test Result Validation.

### HTTP Methods Tested

- GET
- POST
- PUT
- PATCH
- DELETE

### How to Run

**Step 1: Install Pytest**

```bash
pip install pytest
```

**Step 2: Execute the Test File**

```bash
pytest -v -s API_TESTING_USING_PYTEST.py
```

### Command Explanation

| Command | Description |
|---|---|
| `pytest` | Executes the test cases. |
| `-v` | Displays detailed test execution results. |
| `-s` | Displays print statements in the terminal. |
| `API_TESTING_USING_PYTEST.py` | Specifies the test file to execute. |

### Expected Output

```text
API_TESTING_USING_PYTEST.py::test_get PASSED
API_TESTING_USING_PYTEST.py::test_post PASSED
API_TESTING_USING_PYTEST.py::test_put PASSED
API_TESTING_USING_PYTEST.py::test_patch PASSED
API_TESTING_USING_PYTEST.py::test_delete PASSED

================ 5 passed ================
```

The actual execution results depend on API availability and response status codes.

---

## API Base URL

The project uses the following public testing API:

```text
https://jsonplaceholder.typicode.com/posts/
```

## Difference Between the Three Approaches

| Feature | Python API Testing | POM | Pytest + POM |
|---|---|---|---|
| Requests Library | Yes | Yes | Yes |
| Classes | No | Yes | Yes |
| Functions | Yes | Yes | Yes |
| Assertions | Optional | Yes | Yes |
| Automatic Test Execution | No | No | Yes |
| Test Execution Report | No | No | Yes |

## Important Note

JSONPlaceholder is a fake online REST API used for testing and learning purposes.

POST, PUT, PATCH, and DELETE requests return simulated responses. They do not permanently modify the server's stored data.

## Conclusion

This project provides practical knowledge of API testing using Python and different testing approaches.

It demonstrates how to perform HTTP operations using the Requests library, organize API methods using the Page Object Model, and automate test execution using Pytest.

Through this project, the fundamentals of REST API testing, HTTP methods, JSON responses, status code validation, assertions, and automated testing can be understood.
