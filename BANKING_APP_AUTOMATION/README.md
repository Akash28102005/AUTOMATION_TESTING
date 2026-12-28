# Banking REST API Testing using Flask and Python

## Project Description

This project demonstrates the development and testing of a simple Banking REST API using Python Flask.

The Flask application provides different banking operations such as user login, checking account balance, adding beneficiaries, viewing beneficiaries, transferring money, viewing transaction history, and deleting beneficiaries.

API testing is performed using the Python `Requests` library to send HTTP requests and validate the API responses.

## Features

- User Login Authentication
- Check Account Balance
- Add New Beneficiary
- View Beneficiaries
- Money Transfer
- View Transaction History
- Delete Beneficiary
- Bearer Token Authentication
- HTTP Status Code Validation
- API Response Verification

## Technologies Used

- Python
- Flask
- Requests Library
- REST API
- JSON
- HTTP Methods (GET, POST, PUT, PATCH, DELETE)

## Project Structure

```text
Banking-API-Testing/
│
├── banking_app.py
├── banking_test.py
└── README.md
```

## Installation and Setup

### Step 1: Install Python

Make sure Python is installed on your system.

Verify the installation:

```bash
python --version
```

### Step 2: Install Required Libraries

Open the terminal in your project folder and execute:

```bash
pip install flask
pip install requests
```

Or install both libraries together:

```bash
pip install flask requests
```

## How to Run the Project

The project contains two Python files:

- `banking_app.py` – Contains the Flask Banking API application.
- `banking_test.py` – Contains the API testing script.

Both files must be executed separately using two terminals.

### Step 1: Start the Flask Banking Application

Open the first terminal and execute:

```bash
python banking_app.py
```

The Flask application will start on port `5001`.

Base URL:

```text
http://127.0.0.1:5001/api
```

Keep this terminal running while performing API testing.

### Step 2: Execute the API Testing Script

Open a second terminal in the same project folder and execute:

```bash
python banking_test.py
```

The testing script sends HTTP requests to the Flask application and verifies the responses.

## API Endpoints

| No. | HTTP Method | API Endpoint | Description |
|---|---|---|---|
| 1 | POST | `/api/login` | User login |
| 2 | GET | `/api/accounts/101/balance` | Check account balance |
| 3 | POST | `/api/beneficiaries` | Add beneficiary |
| 4 | GET | `/api/beneficiaries` | View beneficiaries |
| 5 | POST | `/api/transfers` | Transfer money |
| 6 | GET | `/api/transactions` | View transaction history |
| 7 | DELETE | `/api/beneficiaries/1` | Delete beneficiary |

## Authentication Details

The application uses Bearer Token Authentication to protect banking operations.

Demo Login Credentials:

| Field | Value |
|---|---|
| Username | rahul |
| Password | rahul123 |
| Token | demo-token-123 |

Authorization Header:

```text
Authorization: Bearer demo-token-123
```

The authorization header must be included when accessing protected API endpoints.

## HTTP Methods Used in API Testing

### 1. GET Method – Check Account Balance

Retrieves the account balance using the account ID.

Endpoint:

```text
GET /api/accounts/101/balance
```

Expected Status Code: `200 OK`

### 2. POST Method – Add Beneficiary

Adds a new beneficiary by providing the beneficiary name and account number.

Endpoint:

```text
POST /api/beneficiaries
```

Sample JSON:

```json
{
    "name": "Akash",
    "account_number": "1234567890"
}
```

Expected Status Code: `201 Created`

### 3. PUT Method – Update Complete Details

PUT is used to update the complete beneficiary details.

Endpoint:

```text
PUT /api/beneficiaries/1
```

Sample JSON:

```json
{
    "name": "Akash Kumar",
    "account_number": "9876543210"
}
```

Expected Status Code: `200 OK`

### 4. PATCH Method – Update Specific Field

PATCH is used to update a specific beneficiary field.

Endpoint:

```text
PATCH /api/beneficiaries/1
```

Sample JSON:

```json
{
    "name": "Akash"
}
```

Expected Status Code: `200 OK`

### 5. DELETE Method – Delete Beneficiary

Deletes a beneficiary using the beneficiary ID.

Endpoint:

```text
DELETE /api/beneficiaries/1
```

Expected Status Code: `200 OK`

## Important Note About PUT and PATCH

The current `banking_app.py` file implements GET, POST, and DELETE methods.

The PUT and PATCH test cases are included in `banking_test.py`, but their corresponding API endpoints need to be implemented in the Flask application before those tests can pass.

## API Testing Process

1. Start the Flask application.
2. Open another terminal.
3. Run the `banking_test.py` file.
4. The Requests library sends HTTP requests to the Flask API.
5. The Flask application processes each request.
6. The API returns a JSON response and HTTP status code.
7. The testing script verifies the response using assertions.
8. The test results are displayed in the terminal.

## Sample Execution Commands

**Terminal 1 – Start Flask Application**

```bash
python banking_app.py
```

**Terminal 2 – Run API Testing**

```bash
python banking_test.py
```

## Conclusion

This project provides practical experience in developing and testing REST APIs using Python Flask and the Requests library. It demonstrates different HTTP methods, Bearer Token Authentication, JSON request and response handling, status code validation, and API response verification.
