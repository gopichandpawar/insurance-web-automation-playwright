from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.vehicle_locators import VehicleLocators

class VehiclePage:
    def __init__(self, driver):
        self.driver = driver

    def Enter_Register_Number(self,veh_data):
        register_number = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,VehicleLocators.REGISTRATION_NUMBER))
        )
        register_number.send_keys(veh_data['reg_num'])

    def Choose_the_Make(self,veh_data):
        make = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,VehicleLocators.MAKE))
        )
        select = Select(make)
        select.select_by_value(veh_data['make'])

    def Choose_the_Model(self,veh_data):
        model = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,VehicleLocators.MODEL))
        )
        model.send_keys(veh_data['model'])

    def Click_Diesel(self):
        diesel = WebDriverWait(self.driver,15).until(
            EC.element_to_be_clickable((By.XPATH,VehicleLocators.FUEL_TYPE))
        )
        diesel.click()

    def Choose_the_Year(self,veh_data):
        year = WebDriverWait(self.driver,15).until(
            EC.visibility_of_element_located((By.XPATH,VehicleLocators.YEAR))
        )
        year.send_keys(veh_data['year'])

    def Click_Yes(self):
        diesel = WebDriverWait(self.driver,15).until(
            EC.element_to_be_clickable((By.XPATH,VehicleLocators.POLICY))
        )
        diesel.click()

    def Click_View_Plans(self):
        plan = WebDriverWait(self.driver,15).until(
            EC.element_to_be_clickable((By.XPATH,VehicleLocators.VIEW_PLANS))
        )
        plan.click()