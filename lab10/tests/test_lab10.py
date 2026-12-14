from lab10.pages.interactions import (
    AlertsPage,
    DragAndDropPage,
    NotificationPage,
)


def test_alert_drag_and_notification_work_twice(driver, base_url, wait):
    alerts = AlertsPage(driver, base_url, wait)
    drag_and_drop = DragAndDropPage(driver, base_url, wait)
    notification = NotificationPage(driver, base_url, wait)

    for _ in range(2):
        alert_text = alerts.open().accept_alert()
        assert alert_text == "I am a JS Alert"
        assert alerts.result() == "You successfully clicked an alert"

        assert drag_and_drop.open().headers() == ("A", "B")
        drag_and_drop.move_first_column_to_second()
        assert drag_and_drop.wait_for_headers(("B", "A")) == ("B", "A")

        assert notification.open().request_message() in {
            "Action successful",
            "Action unsuccessful, please try again",
            "Action unsuccesful, please try again",
        }
