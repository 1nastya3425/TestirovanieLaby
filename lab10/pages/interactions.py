from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class Page:
    def __init__(self, driver, base_url, wait):
        self.driver = driver
        self.base_url = base_url
        self.wait = wait

    def open(self):
        self.driver.get(f"{self.base_url}{self.PATH}")
        return self


class AlertsPage(Page):
    PATH = "/javascript_alerts"
    BUTTON = (By.CSS_SELECTOR, 'button[onclick="jsAlert()"]')
    RESULT = (By.ID, "result")

    def accept_alert(self):
        self.wait.until(EC.element_to_be_clickable(self.BUTTON)).click()
        alert = self.wait.until(EC.alert_is_present())
        text = alert.text
        alert.accept()
        return text

    def result(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.RESULT)
        ).text


class DragAndDropPage(Page):
    PATH = "/drag_and_drop"
    FIRST = (By.ID, "column-a")
    SECOND = (By.ID, "column-b")
    HEADERS = (By.CSS_SELECTOR, "#columns .column header")

    def headers(self):
        return tuple(
            header.text
            for header in self.driver.find_elements(*self.HEADERS)
        )

    def move_first_column_to_second(self):
        source = self.wait.until(EC.visibility_of_element_located(self.FIRST))
        target = self.wait.until(EC.visibility_of_element_located(self.SECOND))
        # Start the HTML5 drag with a pointer move inside the source.
        (
            ActionChains(self.driver)
            .click_and_hold(source)
            .move_by_offset(15, 0)
            .move_to_element(target)
            .move_by_offset(5, 0)
            .release()
            .perform()
        )

    def wait_for_headers(self, expected):
        def read_changed_headers(_driver):
            headers = self.headers()
            return headers if headers == expected else False

        return self.wait.until(read_changed_headers)


class NotificationPage(Page):
    PATH = "/notification_message"
    LINK = (By.LINK_TEXT, "Click here")
    FLASH = (By.ID, "flash")

    def request_message(self):
        link = self.wait.until(EC.element_to_be_clickable(self.LINK))
        link.click()
        self.wait.until(EC.staleness_of(link))
        notice = self.wait.until(EC.visibility_of_element_located(self.FLASH))
        return notice.text.splitlines()[0].strip()
