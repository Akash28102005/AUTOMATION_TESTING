
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:

    driver.maximize_window()

    # OPEN WEBSITE
    driver.get("https://www.saucedemo.com/")

    # 1. LOGIN
    username = wait.until(
        EC.presence_of_element_located((By.ID, "user-name"))
    )
    username.send_keys("standard_user")

    driver.find_element(By.ID, "password").send_keys("secret_sauce")

    driver.find_element(By.ID, "login-button").click()

    assert "inventory.html" in driver.current_url
    print("Login Successful")

    # 2. ADD PRODUCT TO CART
    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()

    cart_count = driver.find_element(
        By.CLASS_NAME, "shopping_cart_badge"
    ).text

    assert cart_count == "1"
    assert "cart.html" in driver.current_url

    print("Product added to cart successfully")

    # 3. CHECKOUT
    driver.find_element(By.ID, "checkout").click()

    driver.find_element(By.ID, "first-name").send_keys("Akash")
    driver.find_element(By.ID, "last-name").send_keys("K")
    driver.find_element(By.ID, "postal-code").send_keys("641025")

    driver.find_element(By.ID, "continue").click()

    # FINISH ORDER
    driver.find_element(By.ID, "finish").click()

    message = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "complete-header")
        )
    ).text

    assert message == "Thank you for your order!"

    print("Checkout Completed Successfully")

    # 4. BACK TO HOME
    driver.find_element(By.ID, "back-to-products").click()

    assert "inventory.html" in driver.current_url

    print("Back to Home Successfully")

    # 5. LOGOUT
    driver.find_element(
        By.ID, "react-burger-menu-btn"
    ).click()

    logout = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "logout_sidebar_link")
        )
    )

    logout.click()

    assert "saucedemo.com" in driver.current_url

    print("Logout Successful")

except Exception as e:

    print("Error:", e)

finally:

    driver.quit()
