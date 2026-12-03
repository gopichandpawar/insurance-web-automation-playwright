from pages.base_page import BasePage
from pages.insurance_page import InsurancePage
from pages.payment_page import PaymentPage

def test_payment_flow1(page):

    insurance = BasePage(page)
    insurance.Click_Registration_Number()
    insurance.Make_Select()
    insurance.Model_Select()
    insurance.Click_Fuel_Type()
    insurance.Year_Select()
    insurance.Click_Yes()
    insurance.Click_View_Plan()
    insurance.Click_Third_Party_Plan()
    insurance.Buy_This_Plan()

    proposal = InsurancePage(page)
    proposal.Enter_Name()
    proposal.Enter_Date_Of_Birth()
    proposal.Enter_Email()
    proposal.Enter_Phone()
    proposal.Enter_Address()
    proposal.Enter_Nominee_Name()
    proposal.Select_Relationship()
    proposal.Click_Declaration()
    proposal.Enter_Age()
    proposal.Click_Pay()

    payment = PaymentPage(page)
    payment.Payment_Details()