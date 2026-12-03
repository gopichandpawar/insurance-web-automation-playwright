from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.owner_detail_locators import OwnerDetailLocators
from selenium.webdriver.support.ui import Select

class Owner_Detail_Page:
    def __init__(self, driver):
        self.driver = driver

    def Enter_Full_Name(self,own_data):
        full_name = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,OwnerDetailLocators.FULL_NAME))
        )
        full_name.send_keys(own_data['full_name'])

    def Click_Date_Of_Join(self, own_data):
        date_of_join = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located((By.XPATH, OwnerDetailLocators.DATE_OF_BIRTH))
        )
        date_of_join.send_keys(own_data['date_of_join'])

    def Enter_Email(self,own_data):
        email = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,OwnerDetailLocators.EMAIL))
        )
        email.send_keys(own_data['email'])

    def Enter_Phone(self,own_data):
        phone = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,OwnerDetailLocators.PHONE))
        )
        phone.send_keys(own_data['phone'])

    def Enter_Address(self,own_data):
        address = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,OwnerDetailLocators.ADDRESS))
        )
        address.send_keys(own_data['address'])

    def Enter_Nom_Name(self,own_data):
        name = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,OwnerDetailLocators.NOM_NAME))
        )
        name.send_keys(own_data['name'])

    def Enter_Relationship(self,own_data):
        relationship = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,OwnerDetailLocators.RELATIONSHIP))
        )
        select = Select(relationship)
        select.select_by_value(own_data['relationship'])

    def Enter_Age(self,own_data):
        age = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,OwnerDetailLocators.AGE))
        )
        age.send_keys(own_data['age'])

    def Click_Check_Box_Declaration(self):
        declaration = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,OwnerDetailLocators.DECLARATION))
        )
        self.driver.execute_script("arguments[0].click();", declaration)

    def Click_Payable(self):
        payable = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,OwnerDetailLocators.PAYABLE))
        )
        payable.click()