# Python QA Automation Practice

This is a practice project I created while learning Python automation testing.  
It contains two sets of automated tests:

- `selenium_tests/` — tests using Selenium  
- `playwright_tests/` — tests using Playwright

## How to run
1. (Optional) Create a virtual environment:
    ```bash
    python -m venv .ven 
```

2. Install dependencies (if you have a requirements.txt file):  

    ```bash
    pip install -r requirements.txt
```

3. Add your own credentials or tokens in a .env file (do not commit it)

4. Run tests:

    ```bash
    pytest selenium_tests/
    pytest playwright_tests/
```


