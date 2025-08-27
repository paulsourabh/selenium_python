from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.chrome.options import Options
import time
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://www.linkedin.com/")
driver.maximize_window()
try:
    close_button = driver.find_element("xpath", "//button[contains(text(),'✕')]")
    close_button.click()
except NoSuchElementException:
    print("No login popup")
time.sleep(2)
driver.find_element("xpath", "//a[contains(@class,'secondary btn')]").click()
time.sleep(3)
driver.find_element("xpath", "//input[@id='username']").clear()
driver.find_element("xpath", "//input[@id='username']").send_keys("paulsourabh789@gmail.com")
driver.find_element("xpath", "//input[@id='password']").clear()
driver.find_element("xpath", "//input[@id='password']").send_keys("Nanu2580$")
driver.find_element("xpath", "//button[@type='submit']").click()
time.sleep(5)
driver.find_element("xpath", "//img[@width='24']").click()