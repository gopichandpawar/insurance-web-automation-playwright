from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.quote_locators import QuoteLocators

class QuotePage:
    def __init__(self, driver):
        self.driver = driver

    def Click_Third_Party(self):
        third_party = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH,QuoteLocators.THIRD_PARTY))
        )
        third_party.click()

    def Click_Buy_This_Plans(self):
        plans = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH,QuoteLocators.BUY_THIS_PLAN))
        )
        plans.click()
