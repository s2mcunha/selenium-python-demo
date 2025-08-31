from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class MenuPage:
    """
    This class represents the menu section of the website.
    """

    def __init__(self, driver):
        self.driver = driver

    def click_menu_option(self, option):
        """
        Waits for the menu option to be clickable and then clicks it.
        """
        # Wait up to 10 seconds for the menu item to be clickable
        menu = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.LINK_TEXT, option))
        )
        menu.click()