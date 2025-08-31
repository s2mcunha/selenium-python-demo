# This file contains test data used by the Selenium Python test scripts.

# The URL of the website that will be tested.
URL = "https://www.qatesthub.info/"

# A dictionary where:
# - The key is the visible text of a menu option (e.g., "Home", "News").
# - The value is the text expected to appear on the page after clicking that menu option.
MENU_OPTIONS = {
    "Home": "QA Testing Hub",           # When "Home" is clicked, expect "QA Testing Hub" on the page
    "News": "QA News",                  # When "News" is clicked, expect "QA News" on the page
    "E-books": "E-books",               # When "E-books" is clicked, expect "E-books" on the page
    "Blog": "Blog",                     # When "Blog" is clicked, expect "Blog" on the page
    "Events": "Events",                 # When "Events" is clicked, expect "Events" on the page
    "Contact": "Contact Information"    # When "Contact" is clicked, expect "Contact Information" on the page
    }