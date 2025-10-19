# 1. data harus berbentuk excel
# 2. python berinteraksi dengan browser
# 3. pergi ke alamat yang dituju
# 4. handle elemen di dalam website
# 5. automate input data secara berulang

import time
from openpyxl import load_workbook
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# interaksi dengan file excel
wb = load_workbook(filename="Day 2 web automation/data.xlsx")
# print(wb)

sheetrange = wb["Sheet1"]

# setup webdriver
driver = webdriver.Chrome()

driver.get("https://demoqa.com/webtables")
driver.maximize_window()
driver.implicitly_wait(10)

# mulai looping
index = 2

while index <= len(sheetrange["A"]):
    first_name = sheetrange["A" + str(index)].value
    last_name = sheetrange["B" + str(index)].value
    email = sheetrange["C" + str(index)].value
    age = sheetrange["D" + str(index)].value
    salary = sheetrange["E" + str(index)].value
    department = sheetrange["F" + str(index)].value

    # handle add button
    add_btn = driver.find_element(By.ID, "addNewRecordButton")
    add_btn.click()

    # check condition using try
    try:
        WebDriverWait(driver,10).until(EC.visibility_of_element_located((By.ID, "registration-form-modal")))

        # insert data by mix and match
        driver.find_element(By.ID, "firstName").send_keys(first_name)
        driver.find_element(By.ID, "lastName").send_keys(last_name)
        driver.find_element(By.ID, "userEmail").send_keys(email)
        driver.find_element(By.ID, "age").send_keys(age)
        driver.find_element(By.ID, "salary").send_keys(salary)
        driver.find_element(By.ID, "department").send_keys(department)
        driver.find_element(By.ID, "submit").click()

    except TimeoutException:
        print("website sedang error")
        pass

    time.sleep(1)
    print(f"data ke-{index} yaitu {first_name} terinput")
    index = index + 1

print("data sudah terinput semua")
