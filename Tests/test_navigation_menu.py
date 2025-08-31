from selenium import webdriver
import time
from pages.menu_page import MenuPage           # Import the MenuPage class (Page Object)
from resources.test_data import URL, MENU_OPTIONS  # Import test data (URL and menu options)

def main():
    # Start a new Chrome browser session.
    # This will open a new Chrome window controlled by Selenium.
    driver = webdriver.Chrome()
    # Open the target website using the URL from test_data.py.
    driver.get(URL)

    # Create a MenuPage object to interact with the website's menu.
    menu_page = MenuPage(driver)

    all_passed = True  # Variable to track if all tests passed.

    # Loop through each menu option and its expected text.
    for option, expected_text in MENU_OPTIONS.items():
        # Click the specified menu option using the Page Object method.
        menu_page.click_menu_option(option)
        # Wait for the page to load after clicking the menu (simple wait for demo purposes).
        time.sleep(1)
        # Check if the expected text is present in the page source.
        if expected_text in driver.page_source:
            # Print a message if the expected text is found (test passed).
            print(f"[PASS] '{option}' menu: Found expected text '{expected_text}'.")
        else:
            # Print a message if the expected text is NOT found (test failed).
            print(f"[FAIL] '{option}' menu: Expected text '{expected_text}' NOT found!")
            all_passed = False  # Mark as failed if any test fails.
        # Return to the home page for the next test by opening the URL again.
        driver.get(URL)

    # Close the browser after all tests are done.
    driver.quit()

    # Print a summary message at the end to indicate if all tests passed or if any failed.
    if all_passed:
        print("\nAll navigation menu tests PASSED!")
    else:
        print("\nSome navigation menu tests FAILED.")

# This checks if the script is being run directly (not imported as a module).
# If so, it will execute the main() function to start the tests.
if __name__ == "__main__":
    main()