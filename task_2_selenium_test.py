# Task 2: Automated Testing with AI (Simulated via Selenium)
# This script automates a test case for a login page to calculate success/failure rates.
# NOTE: Ensure 'selenium' and 'webdriver-manager' are installed.

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Target URL for a public testing login page
LOGIN_URL = "http://the-internet.herokuapp.com/login" 

def run_login_test(username, password, expected_success):
    """
    Runs a single test case for login functionality.
    
    Args:
        username (str): The username credential.
        password (str): The password credential.
        expected_success (bool): True if successful login is expected.
    
    Returns:
        bool: True if the test outcome matches the expectation.
    """
    
    # Initialize WebDriver (uses webdriver-manager to handle driver compatibility)
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get(LOGIN_URL)
    
    test_passed = False
    
    try:
        # 1. Locate elements and perform login
        driver.find_element(By.ID, "username").send_keys(username)
        driver.find_element(By.ID, "password").send_keys(password)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(1) # Wait for page load/response

        # 2. Verification Logic
        if expected_success:
            # Check for the secure area indicator (Valid case: should succeed)
            if "secure" in driver.current_url:
                print(f"PASS: Valid credentials test successful for user '{username}'.")
                test_passed = True
            else:
                print(f"FAIL: Valid credentials test failed (did not reach secure area).")
        else:
            # Check for error message (Invalid case: should fail with message)
            error_message_element = driver.find_element(By.ID, "flash")
            if "invalid" in error_message_element.text:
                print(f"PASS: Invalid credentials test successful (error message displayed).")
                test_passed = True
            else:
                print(f"FAIL: Invalid credentials test failed (no expected error message).")

    except Exception as e:
        print(f"CRITICAL FAIL: An exception occurred during test execution: {e}")
        
    finally:
        driver.quit()
        return test_passed

# --- Test Case Execution ---
valid_user = "tomsmith"
valid_pass = "SuperSecretPassword!"
invalid_user = "baduser"
invalid_pass = "wrongpassword"

print("--- Running Automated Login Tests ---")
valid_test_result = run_login_test(valid_user, valid_pass, expected_success=True)
invalid_test_result = run_login_test(invalid_user, invalid_pass, expected_success=False)

# Calculate and display results
total_tests = 2
passed_tests = int(valid_test_result) + int(invalid_test_result)
success_rate = (passed_tests / total_tests) * 100

print("\n===============================")
print(f"Total Tests Run: {total_tests}")
print(f"Tests Passed: {passed_tests}")
print(f"Success/Failure Rate: {success_rate:.0f}% Pass")
print("===============================")