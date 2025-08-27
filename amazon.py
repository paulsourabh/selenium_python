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
driver.find_element("xpath", "//button[text()='Continue shopping']").click()
time.sleep(5)
driver.find_element("xpath", "//input[@data-action-type='DISMISS']").click()
driver.find_element("xpath", "//input[@type='text']").send_keys("S25 Ultra mobile")
time.sleep(3)
driver.find_element("xpath", "//div[@aria-label='s25 ultra mobile phone']").click()
time.sleep(5)

add = None
try:
    add=driver.find_element("xpath", "//button[@id='a-autoid-3-announce']")
except NoSuchElementException:
    add=driver.find_element("xpath", "//button[@id='a-autoid-1-announce']")

if add is not None:
    driver.execute_script("arguments[0].scrollIntoView();", add)
    driver.execute_script("arguments[0].click();", add)
time.sleep(2)
driver.execute_script("window.scrollTo(0, 0);")
driver.find_element("xpath", "//div[@id='nav-cart-text-container']//span[@class='nav-line-2']").click()
time.sleep(2)
driver.find_element("xpath","//input[@name='proceedToRetailCheckout']").click()