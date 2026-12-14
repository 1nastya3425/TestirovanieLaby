class AlertsPage:
    PATH = "/javascript_alerts"
    ALERT = "button[onclick='jsAlert()']"
    RESULT = "#result"

    def __init__(self, browser):
        self.browser = browser

    def open(self):
        self.browser.open(self.PATH)
        return self

    def open_alert(self):
        self.browser.element(self.ALERT).click()
        return self.browser.driver.switch_to.alert

    @property
    def result(self):
        return self.browser.element(self.RESULT)
