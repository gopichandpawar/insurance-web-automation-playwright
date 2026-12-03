class BasePage:
    def __init__(self,page):
        self.page = page

    def Click_Registration_Number(self):
        reg_num = self.page.get_by_label("Registration number")
        reg_num.fill("MH29BY0213")

    def Make_Select(self):
        make = self.page.locator("#vehicle-make")
        make.select_option("maruti")

    def Model_Select(self):
        model = self.page.locator("#vehicle-model")
        model.select_option("swift")

    def Click_Fuel_Type(self):
        fuel_type = self.page.get_by_text("Diesel")
        fuel_type.click()

    def Year_Select(self):
        year = self.page.locator("#vehicle-year")
        year.select_option("2025")

    def Click_Yes(self):
        yes = self.page.get_by_text("Yes").nth(0)
        yes.click()

    def Click_View_Plan(self):
        view_plan = self.page.get_by_text("View plans")
        view_plan.click()

    def Click_Third_Party_Plan(self):
        third_party = self.page.get_by_text("Third-party").nth(0)
        third_party.click()

    def Buy_This_Plan(self):
        buy_plan = self.page.get_by_text("Buy this plan")
        buy_plan.click()