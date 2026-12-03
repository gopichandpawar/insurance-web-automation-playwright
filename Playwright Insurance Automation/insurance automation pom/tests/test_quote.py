from pages.quote_page import QuotePage
from pages.vehicle_page import VehiclePage
from test_data.test_data1 import VEHICLE

def test_quote_page(driver):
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

    except Exception as e:
        driver.save_screenshot("utils/screenshot/abc.png")
        print(f"script failed: {e}")