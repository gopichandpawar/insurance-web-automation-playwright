class PaymentPage:
    def __init__(self,page):
        self.page = page

    def Payment_Details(self):
        # Switch to the payment iframe
        payment_frame = self.page.frame_locator("//iframe[@title='SecurePay payment gateway']")

        # Fill card details inside iframe
        payment_frame.locator("#c").fill("1234567890123456")  # Card number
        payment_frame.get_by_label("Expiry (MMYY)").fill("1226")  # Expiry
        payment_frame.get_by_label("CVV").fill("123")

        # Click Pay button inside iframe
        payment_frame.locator("#pay").click()