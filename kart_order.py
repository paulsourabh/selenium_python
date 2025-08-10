from selenium import webdriver
from selenium.common import NoSuchElementException
#from selenium.webdriver import Keys
#from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://www.flipkart.com/")
driver.maximize_window()
try:
    close_button = driver.find_element("xpath", "//button[contains(text(),'✕')]")
    close_button.click()
except NoSuchElementException:
    print("No login popup")

search_box = driver.find_element("xpath", "//input[@type='text']")
search_box.send_keys("one plus mobile")
dropdown_options = driver.find_elements("xpath", "//form[contains(@class,'header-form-search')]")
time.sleep(2)
first_product = driver.find_element("xpath", "//div[@class='_3idirA']")
first_product.click()
mobile = driver.find_element("xpath", "(//div[contains(text(),'OnePlus')])[1]")
mobile.click()
print(driver.window_handles)
driver.switch_to.window(driver.window_handles[1])
time.sleep(5)
buy_now = driver.find_element("xpath", "//button[text()='Buy Now']")
driver.execute_script("arguments[0].scrollIntoView();", buy_now)
buy_now.click()