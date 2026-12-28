
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# =================================
# PAGE OBJECT MODEL CLASS
# =================================

class SauceDemo:

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # LOGIN
    def login(self):

        username = self.wait.until(
            EC.presence_of_element_located((By.ID, "user-name"))
        )

        username.send_keys("standard_user")

        self.driver.find_element(
            By.ID, "password"
        ).send_keys("secret_sauce")

        self.driver.find_element(
            By.ID, "login-button"
        ).click()

        assert "inventory.html" in self.driver.current_url

        print("Login Successful")

    # ADD PRODUCT TO CART
    def add_cart(self):

        self.driver.find_element(
            By.ID, "add-to-cart-sauce-labs-backpack"
        ).click()

        self.driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()

        cart_count = self.driver.find_element(
            By.CLASS_NAME, "shopping_cart_badge"
        ).text

        assert cart_count == "1"

        assert "cart.html" in self.driver.current_url

        print("Product added to cart successfully")

    # CHECKOUT
    def check_out(self):

        self.driver.find_element(
            By.ID, "checkout"
        ).click()

        self.driver.find_element(
            By.ID, "first-name"
        ).send_keys("Akash")

        self.driver.find_element(
            By.ID, "last-name"
        ).send_keys("K")

        self.driver.find_element(
            By.ID, "postal-code"
        ).send_keys("641025")

        self.driver.find_element(
            By.ID, "continue"
        ).click()

        self.driver.find_element(
            By.ID, "finish"
        ).click()

        message = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "complete-header")
            )
        ).text

        assert message == "Thank you for your order!"

        print("Checkout Completed Successfully")

    # BACK TO HOME
    def back_home(self):

        self.driver.find_element(
            By.ID, "back-to-products"
        ).click()

        assert "inventory.html" in self.driver.current_url

        print("Back to Home Successfully")

    # LOGOUT
    def log_out(self):

        self.driver.find_element(
            By.ID, "react-burger-menu-btn"
        ).click()

        logout = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "logout_sidebar_link")
            )
        )

        logout.click()

        assert "saucedemo.com" in self.driver.current_url

        print("Logout Successful")


# =================================
# MAIN EXECUTION
# =================================

driver = webdriver.Chrome()

try:

    driver.maximize_window()

    driver.get("https://www.saucedemo.com/")

    # CREATE OBJECT
    demo = SauceDemo(driver)

    # CALL METHODS
    demo.login()

    demo.add_cart()

    demo.check_out()

    demo.back_home()

    demo.log_out()

except Exception as e:

    print("Error:", e)

finally:

    driver.quit()
