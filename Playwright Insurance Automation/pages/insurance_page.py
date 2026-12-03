class InsurancePage:
    def __init__(self,page):
        self.page = page

    def Enter_Name(self):
        name = self.page.locator("#owner-name")
        name.fill("Gopichand Pawar")

    def Enter_Date_Of_Birth(self):
        date_of_birth = self.page.locator("#owner-dob")
        date_of_birth.fill("12/03/2000")

    def Enter_Email(self):
        email = self.page.locator("#owner-email")
        email.fill("gopichandpawar@gmail.com")

    def Enter_Phone(self):
        phone = self.page.locator("#owner-phone")
        phone.fill("7499552687")

    def Enter_Address(self):
        address = self.page.locator("#owner-address")
        address.fill("At Bechkheda Po. Bhamb Raja Tal Yavalmal Di. Yavatmal")

    def Enter_Nominee_Name(self):
        nominee_name = self.page.locator("#nominee-name")
        nominee_name.fill("Vanita Pawar")

    def Select_Relationship(self):
        relationship = self.page.locator("#nominee-relation")
        relationship.select_option("mother")

    def Click_Declaration(self):
        declaration = self.page.locator("#declaration")
        declaration.check()

    def Enter_Age(self):
        age = self.page.locator("#nominee-age")
        age.fill("26")

    def Click_Pay(self):
        pay = self.page.locator("//button[@type='submit']")
        pay.click()