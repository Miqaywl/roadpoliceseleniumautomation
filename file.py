import time
import re
import tkinter as tk


from selenium.webdriver.remote.webdriver import WebDriver


from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from pages.general import BasePage
from src.selectors import Selectors
from find_location import FindLocation
from selenium.webdriver.support import expected_conditions as EC

from plyer import notification
from src.driver_file import Driver


def show_notification(text):

    notification.notify(
        title="Уведомление",
        message=text,
        timeout=5
    )

closest_date = [31, 12, 2025]
# driver_global: Optional[WebDriver] = None


def my_func(socqart_number, phone_number, selected_option, email, interval=120, driver: WebDriver = None):



    interval = int(interval)

    page = BasePage(driver)

    def pick_date(page):
        page.click(Selectors.date_input)
        checked = 0
        max_months = 12
        # page.click(Selectors.next_month)
        enabled_days = []
        while checked < max_months:
            try:
                time.sleep(5)
                WebDriverWait(driver, 45).until(
                    EC.invisibility_of_element(Selectors.bernvum_e)
                )
                time.sleep(5)

            except TimeoutException:
                page.click(Selectors.next_month)
                checked += 1
                print(f"Switching to the next month {checked + 1}")
                time.sleep(5)

                while True:
                    try:
                        WebDriverWait(driver, 50).until(
                            EC.invisibility_of_element(Selectors.bernvum_e)
                        )
                        break  # success
                    except TimeoutException:
                        print('Timeoutexception: starting again')
                        my_func(socqart_number, phone_number, selected_option, email, interval)
                        time.sleep(2)
            enabled_days = driver.find_elements(
                By.CSS_SELECTOR,
                ".flatpickr-day:not(.flatpickr-disabled):not(.prevMonthDay):not(.nextMonthDay)"
            )

            if enabled_days:
                print(f"Find days: {len(enabled_days)}")
                print("Click on available day:", enabled_days[0].text)
                enabled_days[0].click()
                return True  # success
            else:
                page.click(Selectors.next_month)
                checked += 1
                print(f"Switching to the next month {checked + 1}")
                time.sleep(8)
                # my_sleep(8)

        print("There is no available days in 12 months.")
        return False

    import threading
    import time
    from selenium.common.exceptions import NoAlertPresentException, InvalidSessionIdException

    def alert_watcher(driv):
        try:
            while not driv.session_id is not None:
                try:
                    alert = driv.switch_to.alert
                    print("Alert appeared with text:", alert.text)
                    alert.accept()
                    print("Alert accepted.")
                except NoAlertPresentException:
                    pass
                except InvalidSessionIdException:
                    print("Driver session ended. Stopping alert watcher.")
                    break
                except Exception as e:
                    print("Unexpected error in alert watcher:", e)
                time.sleep(1)
        except Exception as e:
            print("Watcher thread error:", e)

    socqart_number = str(socqart_number)
    phone_number = str(phone_number)

    threading.Thread(target=alert_watcher, args=(driver,), daemon=True).start()

    # page = BasePage(driver)
    page.open("https://roadpolice.am/hy")
    page.click((By.CLASS_NAME, Selectors.mutq_button))
    time.sleep(1)
    page.type((By.CSS_SELECTOR, Selectors.socqart), socqart_number)
    time.sleep(1)
    page.type((By.CSS_SELECTOR, Selectors.phone_field), phone_number)
    time.sleep(2)
    page.click((By.ID, Selectors.mutq))




    try:
        page.find(Selectors.glxavor_ej)

        print('Starting...')
        show_notification('Starting...')
    except TimeoutException:
        sms_code = []
        print('Starting...')
        show_notification('Starting...')
        def submit():
            code = entry.get()
            sms_code.append(code)
            print(f"Code received: {sms_code[0]}")

            sms = sms_code[0]
            page.type((By.CSS_SELECTOR, Selectors.sms_text), sms)
            page.click((By.ID, Selectors.sms_submit))

            window.destroy()

        window = tk.Tk()
        window.title("SMS code")
        tk.Label(window, text="Enter the code from SMS:").grid(padx=10, pady=5)

        entry = tk.Entry(window)
        entry.grid(column=1, padx=10, pady=5)
        submit_btn = tk.Button(window, text="Ուղարկել", command=submit)
        submit_btn.grid(row=2, columnspan=2, pady=10)

        window.mainloop()

    page.click((By.CSS_SELECTOR, Selectors.qnutyan_selection))

    page.click((By.XPATH, Selectors.qnnutyun))

    page.click(Selectors.bajin_dropdown)


    all_places = page.find_all(Selectors.bajinner)
    places = [elem.text.strip() for elem in all_places if elem.text.strip()]

    locator = FindLocation()


    user_location = locator.get_client_location()
    closest_city = locator.find_closest_city(user_location)


    if selected_option:
        for i, text in enumerate(places):
            if re.search(fr"\b{selected_option}\b", text):

                page.click((By.CSS_SELECTOR, f'li.select2-results__option:nth-child({i+2})'))

    else:
        for i, text in enumerate(places):
            if re.search(fr"\b{closest_city}\b", text):

                page.click((By.CSS_SELECTOR, f'li.select2-results__option:nth-child({i+2})'))










    time.sleep(3)
    page.type((By.ID, "email-a"), str(email))
    time.sleep(2)
    print("Selecting the day...")



    while True:
        try:
            WebDriverWait(driver, 50).until(
                EC.invisibility_of_element(Selectors.bernvum_e)
            )
            break  # success
        except TimeoutException:
            print('Timeoutexception: starting again')
            drv = Driver.driver_headless()
            my_func(socqart_number, phone_number, selected_option, email, interval, driver=drv)
            time.sleep(2)
    pick_date(page)

    time.sleep(10)
    print("Checking if the day is already taken")

    date_element = driver.find_element(By.ID, "date-input")  # use actual ID here

    time.sleep(20)
    time_t = page.get_text(Selectors.jam_input)

    print(f"jam {time_t}")
    date_value = ''
    if time_t != '':

        date_value = date_element.get_attribute("value")
        den = date_value.split('-')
        if int(den[1]) <= closest_date[1] and int(den[0]) <= closest_date[0]:
            closest_date[0] = int(den[0])
            closest_date[1] = int(den[1])
            closest_date[2] = int(den[2])
            print(closest_date)



        print(f'The closest date: {date_value.split('-')}')
        page.click((By.ID, "vehicle-license-submit"))
    else:
        show_notification('No day was found. Starting again...')

        time.sleep(5)
    show_notification(f'The closest date: {date_value.split('-')}, at {time_t}')
    try:
        while True:
            print('Starting new iteration')
            # show_notification(f"Waiting {interval} seconds before next check...")
            print(f"Waiting {interval} seconds before next check...")

            time.sleep(interval)
            drv = Driver.driver_headless()
            my_func(socqart_number, phone_number, selected_option, email, interval, driver=drv)



    except Exception as e:
        print(f"Error: {e}")




