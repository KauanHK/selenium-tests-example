from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException


class SofascoreElements:

    def __init__(self, driver: WebDriver) -> None:
        self._driver = driver
    
    def goto(self) -> None:
        self._driver.get("https://www.sofascore.com/")
    
    def get_search_input(self, timeout: int = 10) -> WebElement:
        return WebDriverWait(self._driver, timeout).until(
            EC.element_to_be_clickable((By.ID, "search-input"))
        )
    
    def get_search_results(self, timeout: int = 10) -> list[WebElement]:
        return WebDriverWait(
            driver=self._driver,
            timeout=timeout,
            ignored_exceptions=[StaleElementReferenceException]
        ).until(
            EC.visibility_of_any_elements_located((By.CSS_SELECTOR, ".sc-b5c8152a-0.fdocee"))
        )
