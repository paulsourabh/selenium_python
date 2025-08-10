from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://www.flipkart.com/")
driver.maximize_window()
search_box = driver.find_element("xpath", "//input[@type='text']")
search_box.send_keys("one plus")
dropdown_options = driver.find_elements("xpath", "//form[contains(@class,'header-form-search')]")
time.sleep(2)
for index, option in enumerate(dropdown_options):
    print(f"link present in {index+1} option: {option.get_attribute('href')}")
    print(f"text present in {index+1} option: {option.text}")
    if "one plus mobile" in option.text:
        option.click()
        break
else:
    print("no mobiles")