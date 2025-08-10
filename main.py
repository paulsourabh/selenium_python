from selenium import webdriver
#from selenium.webdriver.chrome.service import Service
#from webdriver_manager.chrome import ChromeDriverManager
#driver = webdriver.Chrome(service=Service(ChromeDriverManager().install())) //below4.6
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time
options = Options()
options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
driver.find_element(By.ID, "checkBoxOption1").click()
switch_text = driver.find_element(By.XPATH, "//legend[text()='Switch Tab Example']")
switch_text_print = switch_text.text
print(switch_text_print)
driver.find_element(By.ID, "openwindow").click()
time.sleep(2)
print(driver.window_handles)
driver.switch_to.window(driver.window_handles[1])
driver.minimize_window()
driver.find_element("xpath","//div[@id]//a[contains(@href,'/blog')]").click()