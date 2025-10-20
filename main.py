from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
import os
import time
from dotenv import load_dotenv

load_dotenv()
service = Service("./chromedriver.exe")
options = Options()
password = os.getenv("PASSWORD")

options.add_experimental_option("detach", True)

driver = webdriver.Chrome(service=service, options=options)

def login():
    driver.get("https://robota.ua/auth/login")

    email_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "otp-username"))
    )
    email_input.clear()
    email_input.send_keys("romanovskyyroman@gmail.com")

    password_input = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='password']"))
    )
    password_input.clear()
    password_input.send_keys(password)

    try:
        llogin_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button/div[contains(text(), 'Увійти')]")))
        llogin_button.click()

        print("✅ Login effettuato con successo!")


    except:
        print("⚠️ Bottone non trovato, procedi manualmente.")
    time.sleep(10)
        
    driver.get("https://robota.ua/zapros/filters")
    time.sleep(5)
    
    search = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "body > app-root > div > alliance-jobseeker-vacancies-mobile-filters-page > div.santa-flex-grow.santa-flex.santa-flex-col.santa-space-y-20.santa-p-20.ng-star-inserted > lib-filter-list-view:nth-child(2) > div > div > div > div")))
    search.click()
    time.sleep(5)
    
    searching = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']")))
    searching.click()
    searching.send_keys("Junior Python")
    time.sleep(5)   
    cliking = WebDriverWait(driver , 10).until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'Junior Python')]")))
    cliking.click()
    time.sleep(5)
    conferm = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "body > app-root > div > alliance-jobseeker-vacancies-mobile-filters-page > div.shadow-container.santa-sticky.santa-bottom-0.santa-z-50.ng-star-inserted > div > santa-button:nth-child(2) > button")))
    conferm.click()
    time.sleep(5)
    
    

login()
