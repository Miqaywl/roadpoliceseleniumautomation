from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import UnexpectedAlertPresentException, NoAlertPresentException



class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10

    def open(self, url):
        self.driver.get(url)

    def find(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_element_located(locator)
        )



    def click(self, locator):
        try:
            WebDriverWait(self.driver, 20).until(
                EC.element_to_be_clickable(locator)
            ).click()
        except UnexpectedAlertPresentException:
            try:
                alert = self.driver.switch_to.alert
                print("Alert text:", alert.text)
                alert.accept()
            except NoAlertPresentException:
                pass
            raise Exception("На странице появился неожиданный алерт. Повторите попытку позже.")

    def type(self, locator, text):
        self.find(locator).send_keys(text)

    def is_displayed(self, locator):
        try:
            return self.find(locator).is_displayed()
        except:
            return False

    def get_text(self, locator):
        return self.find(locator).text

    def wait_until_visible(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def get_title(self):
        return self.driver.title

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def click_by_index(self, locator, index):
        elements = self.driver.find_elements(*locator)
        if len(elements) > index:
            elements[index].click()
        else:
            raise Exception(f"Элемент с индексом {index} не найден")


