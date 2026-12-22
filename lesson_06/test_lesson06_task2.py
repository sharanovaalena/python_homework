from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://gitflic.ru/")
    wait = WebDriverWait(driver, 5)

    driver.add_cookie({
        "name": "SESSION",
        "value": "MzUwYmM2MjQtMzM5YS00OTRjLTg1MzktZmU1YzU0OTRkOWYy",
        "domain": "gitflic.ru"
    })
    driver.add_cookie({
        "name": "cookiesAccepted",
        "value": "true",
        "domain": "gitflic.ru"
    })

    driver.refresh()

    driver.get("https://gitflic.ru/user/sharanova-alena")
    wait.until(EC.url_to_be("https://gitflic.ru/user/sharanova-alena"))

    user1_url = driver.current_url
    assert user1_url == "https://gitflic.ru/user/sharanova-alena"

    driver.delete_all_cookies()

    driver.add_cookie({
            "name": "SESSION",
            "value": "OWE4ODU2ODQtODI3Zi00MjM2LTlhMmItOWU2MTg1YzUzMGQ2",
            "domain": "gitflic.ru"
        })
    driver.add_cookie({
                "name": "cookiesAccepted",
                "value": "true",
                "domain": "gitflic.ru"
        })

    driver.refresh()

    driver.get("https://gitflic.ru/user/anastasia_mix")
    wait.until(EC.url_to_be("https://gitflic.ru/user/anastasia_mix"))

    user2_url = driver.current_url
    assert user2_url == "https://gitflic.ru/user/anastasia_mix"

    assert user1_url != user2_url

    driver.quit()
