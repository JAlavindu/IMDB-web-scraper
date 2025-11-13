from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException
import time

file_path= "movie_details.csv"
# setup
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)


driver.get("https://www.imdb.com/")
print(driver.title)

searchBar = driver.find_element(By.XPATH, "//input[@id='suggestion-search']")
searchBar.send_keys("Inception")
searchButton = driver.find_element(By.XPATH, "//button[@id='suggestion-search-button']")
searchButton.click()

for i in range(1,5):
    if i > 1:
        driver.back()

    # wait till the reults load
    xpath = "//ul[contains(@class, 'ipc-metadata-list')]/li[" + str(i) + "]//a"
    try:
        element = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        )
        driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(0.5)
        element.click()
    except TimeoutException:
        print("Loading took too much time! The element was not found within the timeout period.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    # extract details(title, rating, summary)
    try:
        title = driver.find_element(By.XPATH, "//span[@class='hero__primary-text']")
        print(title.text)


        rating = driver.find_element(By.XPATH,
                                     "//div[@class='sc-4dc495c1-0 fUqjJu']//div[@class='sc-4dc495c1-2 jaffDQ']")
        print(rating.text)


        director = driver.find_element(By.XPATH,
                                       "//a[@class='ipc-metadata-list-item__list-content-item ipc-metadata-list-item__list-content-item--link'][1]")
        print(director.text)
        writer = driver.find_element(By.XPATH,
                                     "//a[@class='ipc-metadata-list-item__list-content-item ipc-metadata-list-item__list-content-item--link'][1]")
        print(writer.text)

        with open(file_path, mode="w", newline='', encoding='utf-8') as file:
            file.write("Title,Rating,Director,Writer\n")
            file.write(f'"{title.text}","{rating.text}","{director.text}","{writer.text}"\n')
    except FileExistsError:
        print(f"Error: The file {file_path} already exists.")
    except Exception as e:
        print(f"An unexpected error occurred while writing to the file: {e}")

driver.quit()

