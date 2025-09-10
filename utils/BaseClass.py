from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec

class BaseClass:
    def __init__(self, driver):
        self.driver = driver

    def do_click(self, by_locator):
        WebDriverWait(self.driver, 10).until(ec.visibility_of_element_located(by_locator)).click()

    def do_send_keys(self, by_locator, text):
        element = WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(by_locator))
        element.clear()
        element.send_keys(text)


    def do_click_input(self, by_locator):
        element = WebDriverWait(self.driver, 15).until(
            ec.element_to_be_clickable(by_locator)
        )
        element.click()

    def enter_text(self, by_locator, text):
        element = WebDriverWait(self.driver, 15).until(
            ec.element_to_be_clickable(by_locator)
        )
        element.clear()
        element.send_keys(text)



    def get_element_text(self, by_locator):
        return WebDriverWait(self.driver, 15).until(ec.presence_of_element_located(by_locator)).text

    def get_visible_text(self, by_locator):
        if by_locator:
            return WebDriverWait(self.driver, 15).until(ec.visibility_of_element_located(by_locator)).text



    def save_screenshot(self, file_path):
        self.driver.save_screenshot(file_path)

    def scroll(self):
        self.driver.execute_script("window.scrollBy(0, 500);")
