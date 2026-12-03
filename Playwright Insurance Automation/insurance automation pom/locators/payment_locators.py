class PaymentLocators:
    IFRAME = "//iframe[@title='SecurePay payment gateway']"
    CARD_NUMBER = "//input[@inputmode='numeric']"
    MONTH_OF_YEAR = "//input[@id='e']"
    CVV = "//input[@id='v']"
    PAY = "//button[@id='pay']"