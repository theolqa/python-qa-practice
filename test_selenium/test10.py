import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

file_path = r'/download1'
service = Service(ChromeDriverManager().install())
options = webdriver.ChromeOptions()

preferences = {
    "download.default_directory": file_path
}
options.add_experimental_option("prefs", preferences)

driver = webdriver.Chrome(service=service, options=options)
driver.get("https://the-internet.herokuapp.com/download")

# Исправлен синтаксис find_element
download_file = driver.find_element(By.CSS_SELECTOR, "a[href*='TextDoc.txt']")
download_file.click()

# Увеличено время ожидания для завершения загрузки
time.sleep(10)
driver.quit()
