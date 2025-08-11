from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.chrome.options import Options
import time
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://www.amazon.com/")
driver.maximize_window()
try:
    close_button = driver.find_element("xpath", "//button[contains(text(),'✕')]")
    close_button.click()
except NoSuchElementException:
    print("No login popup")
time.sleep(3)
driver.find_element("xpath", "//button[text()='Continue shopping']").click()

