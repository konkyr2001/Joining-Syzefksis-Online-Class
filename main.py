import pyautogui
import datetime
import threading
import time
import keyboard
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
load_dotenv()
WEBSITE=os.getenv("WEBSITE")
EMAIL=os.getenv("EMAIL")
PASSWORD=os.getenv("PASSWORD")
print(WEBSITE)
print(EMAIL)
print(PASSWORD)
driver = webdriver.Chrome()
driver.get(WEBSITE)
wait = WebDriverWait(driver, 10)
username_field = wait.until(EC.element_to_be_clickable((By.NAME, "mentor_username")))
password_field = wait.until(EC.element_to_be_clickable((By.NAME, "mentor_password")))
submit_button  = wait.until(EC.element_to_be_clickable((By.NAME, "mentor_login")))

username_field.send_keys(EMAIL)
password_field.send_keys(PASSWORD)
submit_button.click()

tilekatartisi  = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(),' Τηλεκατάρτιση ')]")))
tilekatartisi.click()
eisodos  = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@type='submit' and contains(text(),'Είσοδος')]")))
eisodos.click()
mathima  = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(),'Διαχείριση Καταστροφών και Κρίσεων (150 ωρών GX001)')]")))
mathima.click()
print(eisodos)
# email = driver.find_element(By.XPATH, "//input[@class='form-control' and @name='mentor_username']") 
# password = driver.find_element(By.XPATH, "//input[@class='form-control' and @name='mentor_password']")
# submit = driver.find_element(By.XPATH, "//input[@class='btn' and @name='submit']")
# email.send_keys(EMAIL)
# password.send_keys(PASSWORD)
def timer(timer_runs):
    # (4) The code runs while the boolean is true.
    while timer_runs.is_set():
        time.sleep(3)   # 3 seconds.
# (1) Create the boolean which indicates whether the secondary
# thread runs or not.
timer_runs = threading.Event()
# (2) Initialize it as true.
timer_runs.set()
# (3) Pass it as an argument so it can be read by the timer.
t = threading.Thread(target=timer, args=(timer_runs,))
# t.start()
now = datetime.datetime.now()
print(now)
pyautogui.PAUSE = 0.5
import threading
print("PRESS 0 TO START")
while True: 
    if (keyboard.is_pressed("0")):
        while not keyboard.is_pressed("ESC") or (now.hour == 00 and now.minute == 00):
            print("KANEI CLICK. TO PROGRAMMA 8A KANEI TERMINATE SE: ", 24 - now.hour - 1, " ORES KAI ", 60 - now.minute)
            print("PATA ESC GIA TERMATISMO")
            pyautogui.click()
        break
            
print("terminated")
driver.quit()
SystemExit
