
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from openpyxl import load_workbook

# Read Excel file
workbook = load_workbook("SauceDemo_DDT_TestData.xlsx")

login_sheet = workbook["Login"]
customer_sheet = workbook["Customer"]

URL = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"


# Function to open browser
def open_browser():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(URL)

    wait = WebDriverWait(driver, 10)

    return driver, wait


# Function to login
def login(driver, wait, username, password):
    wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    ).send_keys(username or "")

    driver.find_element(By.ID, "password").send_keys(password or "")

    driver.find_element(By.ID, "login-button").click()


# --------------------------------
# 1. LOGIN DATA-DRIVEN TESTING
# --------------------------------

print("\nLOGIN DATA-DRIVEN TESTING")

for row in login_sheet.iter_rows(min_row=2, values_only=True):

    test_type, username, password, expected = row

    driver, wait = open_browser()

    try:
        login(driver, wait, username, password)

        if expected == "Success":

            wait.until(
                EC.visibility_of_element_located(
                    (By.ID, "inventory_container")
                )
            )

            print(username, " - LOGIN PASSED")

        else:

            wait.until(
                EC.visibility_of_element_located(
                    (By.CSS_SELECTOR, "[data-test='error']")
                )
            )

            print(username, " - LOGIN PASSED (Invalid login rejected)")

    except Exception as e:
        print(username, " - LOGIN FAILED:", e)

    finally:
        driver.quit()


# --------------------------------
# 2. CUSTOMER CHECKOUT DATA-DRIVEN TESTING
# --------------------------------

print("\nCUSTOMER CHECKOUT DATA-DRIVEN TESTING")

for row in customer_sheet.iter_rows(min_row=2, values_only=True):

    first_name, last_name, postal_code = row

    driver, wait = open_browser()

    try:
        # Login
        login(driver, wait, "standard_user", PASSWORD)

        wait.until(
            EC.visibility_of_element_located(
                (By.ID, "inventory_container")
            )
        )

        # Add product to cart
        wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-backpack")
            )
        ).click()

        # Open cart
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

        # Checkout
        wait.until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        ).click()

        # Enter customer details
        wait.until(
            EC.visibility_of_element_located((By.ID, "first-name"))
        ).send_keys(str(first_name))

        driver.find_element(By.ID, "last-name").send_keys(str(last_name))

        driver.find_element(By.ID, "postal-code").send_keys(
            str(postal_code)
        )

        # Continue
        driver.find_element(By.ID, "continue").click()

        # Finish order
        wait.until(
            EC.element_to_be_clickable((By.ID, "finish"))
        ).click()

        # Verify order confirmation
        confirmation = wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "complete-header")
            )
        ).text

        if confirmation == "Thank you for your order!":
            print(first_name, last_name, "- CHECKOUT PASSED")
        else:
            print(first_name, last_name, "- CHECKOUT FAILED")

    except Exception as e:
        print(first_name, last_name, "- CHECKOUT FAILED:", e)

    finally:
        driver.quit()


workbook.close()

print("\nDDT EXECUTION COMPLETED")
