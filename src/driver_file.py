from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class Driver:
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")


    @classmethod
    def driver(cls):
        return webdriver.Chrome()

    @classmethod
    def driver_headless(cls):
        return webdriver.Chrome(options=cls.chrome_options)
