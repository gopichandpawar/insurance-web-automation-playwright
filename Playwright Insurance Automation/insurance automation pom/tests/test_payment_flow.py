from pages.payment_page import PaymentPage
from test_data.test_data1 import PAYMENT
from pages.owner_detail_page import Owner_Detail_Page
from test_data.test_data1 import OWNER
from pages.quote_page import QuotePage
from pages.vehicle_page import VehiclePage
from test_data.test_data1 import VEHICLE

def test_owner_detail_page(driver):
    try:
        vehicle = VehiclePage(driver)
        vehicle.Enter_Register_Number(VEHICLE)
        vehicle.Choose_the_Make(VEHICLE)
        vehicle.Choose_the_Model(VEHICLE)
        vehicle.Click_Diesel()
        vehicle.Choose_the_Year(VEHICLE)
        vehicle.Click_Yes()
        vehicle.Click_View_Plans()

        quote = QuotePage(driver)
        quote.Click_Third_Party()
        quote.Click_Buy_This_Plans()

        owner = Owner_Detail_Page(driver)
        owner.Enter_Full_Name(OWNER)
        owner.Click_Date_Of_Join(OWNER)
        owner.Enter_Email(OWNER)
        owner.Enter_Phone(OWNER)
        owner.Enter_Address(OWNER)
        owner.Enter_Nom_Name(OWNER)
        owner.Enter_Relationship(OWNER)
        owner.Enter_Age(OWNER)
        owner.Click_Check_Box_Declaration()
        owner.Click_Payable()

        payment = PaymentPage(driver)
        payment.Enter_Card_Number(PAYMENT)
        payment.Enter_Month_and_year(PAYMENT)
        payment.Enter_CVV(PAYMENT)
        payment.Enter_Pay()

    except Exception as e:
        driver.save_screenshot("utils/screenshot.py/abc.png")
        print(f"script failed {e}")