# selenium-demo
Automated testing of QA Test Hub (https://www.qatesthub.info/) using Selenium. This project demonstrates best practices and key feature coverage.

## Project Structure

selenium-demo/ ├── LICENSE ├── README.md ├── requirements.txt ├── pages/ │ ├── init.py │ └── base_page.py ├── tests/ │ ├── test_login.py │ └── test_navigation.py ├── results/ └── venv/ ├── Include/ ├── Lib/ │ └── site-packages/ ├── Scripts/ └── pyvenv.cfg


## Setup

1. Clone the repository:
    ```sh
    git clone https://github.com/yourusername/selenium-demo.git
    cd selenium-demo
    ```

2. Create and activate a virtual environment:
    ```sh
    python -m venv venv
    source venv/Scripts/activate  # On Windows
    source venv/bin/activate      # On Unix or MacOS
    ```

3. Install the required dependencies:
    ```sh
    pip install -r requirements.txt
    ```

## Running Tests

To run the tests, use the `pytest` command. For example:

```sh
pytest tests/test_login.py
```

You can also run all tests in the tests directory:

```sh
pytest tests/
``` 

## Directory Overview
pages/: Contains page object model implementations.
init.py: Indicates that the directory is a Python package.
base_page.py: Base page class for common page methods.
tests/: Contains the test cases.
test_login.py: Test cases related to login functionality.
test_navigation.py: Test cases related to navigation functionality.
results/: Directory where test results are stored.
venv/: Virtual environment directory.
requirements.txt: List of dependencies required for the project.
LICENSE: License file for the project.
README.md: This file.

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## Contact
For any questions or inquiries, please contact s2mcunha@hotmail.com.