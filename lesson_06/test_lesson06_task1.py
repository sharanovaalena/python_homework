from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_loading():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    driver.maximize_window()
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    start_button = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[text()='Start']")
    ))
    start_button.click()

    wait.until(driver, 10).until(
        EC.text_to_be_present_in_element((By.ID, 'finish'), "Hello World!")
    )

    finish = driver.find_element(By.ID, "finish")

    driver.save_screenshot("lesson_06/full_page_after.png")

    assert finish.text == "Hello World!"
    driver.quit()
