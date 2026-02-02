from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from time import sleep, time
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://ozh.github.io/cookieclicker/")


sleep(3)

print("Looking for language selection...")

try:
    language_button = driver.find_element(By.ID, value="langSelect-EN")
    sleep(2)
    language_button.click()
    print("English language selected")
except NoSuchElementException:
    print("Language selection not present")

# Get all store items (products 0-17)
item_ids = [f"product{i}" for i in range(18)]

wait_time = 5
timer = time() + wait_time
end_time = time() + 60

sleep(3)
while True:
    try:
        cookie = driver.find_element(By.ID, value="bigCookie")
        cookie.click()
    except StaleElementReferenceException:
        print("trying to click on big cookie")

    if time() > timer:
        try:
            item_to_buy = None
            products = driver.find_elements(by=By.CSS_SELECTOR, value="div[id^='product']")
            upgrades = driver.find_elements(by=By.CSS_SELECTOR, value="div[id^='upgrade']")

            for product in reversed(products):
                if "enabled" in product.get_attribute("class"):
                    item_to_buy = product
                    break

            for upgrade in upgrades:
                if "enabled" in upgrade.get_attribute("class"):
                    item_to_buy = upgrade
                    break

            if item_to_buy:
                if item_to_buy in upgrades:
                    print("An upgrade is purchased")
                else:
                    item_name = item_to_buy.text.split("\n")[0]
                    item_cost = item_to_buy.text.split("\n")[1]
                    print(f"{item_name} has been purchased for {item_cost}")
                item_to_buy.click()

        except (NoSuchElementException, StaleElementReferenceException, ValueError):
            print("The product does not exist")

        timer = time() + wait_time

    if time() > end_time:
        break

total_cookies = driver.find_element(by=By.ID, value="cookies")
total_cookies_text = total_cookies.text.split("\n")[0]
cookie_per_second = total_cookies.text.split("\n")[1]
number = cookie_per_second.split(":")[1].strip()
print(f'Finished with {total_cookies_text} and {number} cookies per second')

