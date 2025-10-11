from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

# Configurazione driver
service = Service("./chromedriver.exe")
options = Options()

# 🔹 Mantieni aperto il browser anche dopo la fine dello script
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(service=service, options=options)

def login():
    driver.get("https://robota.ua/auth/login")

    # Attende il campo email
    email_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "otp-username")))
    email_input.send_keys("romanovskyyroman@gmail.com")
    password_input = WebDriverWait(driver, 15).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='password']")))
    password_input.send_keys("Resper68219201")

    try:
        llogin_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button/div[contains(text(), 'Увійти')]")))
        llogin_button.click()

        print("✅ Login effettuato con successo!")


    except:
        print("⚠️ Bottone non trovato, procedi manualmente.")

    print("✅ Login tentato! Il browser resterà aperto.")
    time.sleep(2)

login()
