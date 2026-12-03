from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.payment_locators import PaymentLocators

class PaymentPage:
    def __init__(self, driver):
        self.driver = driver


    def Enter_Card_Number(self,pay_data):
        iframe = self.driver.find_element(By.XPATH,PaymentLocators.IFRAME)
        self.driver.switch_to.frame(iframe)

        card_num = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,PaymentLocators.CARD_NUMBER))
        )
        card_num.send_keys(pay_data['card_num'])

    def Enter_Month_and_year(self,pay_data):
        month_and_year = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,PaymentLocators.MONTH_OF_YEAR))
        )
        month_and_year.send_keys(pay_data['month'])

    def Enter_CVV(self,pay_data):
        cvv = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,PaymentLocators.CVV))
        )
        cvv.send_keys(pay_data['cvv'])

    def Enter_Pay(self):
        pay = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,PaymentLocators.PAY))
        )
        pay.click()