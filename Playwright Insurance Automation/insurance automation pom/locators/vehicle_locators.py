class VehicleLocators:
    REGISTRATION_NUMBER = "//input[@id='reg-number']"
    MAKE = "//select[@id='vehicle-make']"
    MODEL = "//select[@id='vehicle-model']"
    FUEL_TYPE = "(//div[@class='sm:col-span-2']//button)[2]"
    YEAR = "//select[@id='vehicle-year']"
    POLICY = "(//div[@class='grid grid-cols-2 gap-2']//button)[1]"
    VIEW_PLANS = "//button[@type='submit']"