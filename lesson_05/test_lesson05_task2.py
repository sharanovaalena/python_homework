from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By


def test_submission():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/forms/post")

    sleep(2)

    input_field = driver.find_element(By.NAME, "custname")
    input_field.send_keys("Алена")

    submit_button = driver.find_element(By.XPATH, "//button[text()='Submit']")
    submit_button.click()

    sleep(5)

    assert (
        driver.current_url != "https://qa-territory.online"
    )

    driver.quit()
