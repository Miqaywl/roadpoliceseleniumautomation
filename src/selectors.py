from selenium.webdriver.common.by import By


class Selectors:
    mutq_button = "btn__gradient-text"
    phone_field = "#home-md-hqb-login #phone-number"
    socqart = ".modal__form-box.hqb-home-logins-modals #psn-va"
    mutq = "hqb-login-submit"
    sms_text = ".modal__form-box.hqb-home-logins-modals #token-a"
    sms_submit = "hqb-login-verify"
    qnutyan_selection = ".select2-selection.select2-selection--single"
    qnnutyun = '/html/body/span/span/span[2]/ul/li/ul/li[3]'
    bernvum_e = (By.CLASS_NAME, "calendar-load")
    next_month = (By.CLASS_NAME, "flatpickr-next-month")
    date_input = (By.ID, "date-input")
    available_days = (By.CSS_SELECTOR, ".flatpickr-day:not(.flatpickr-disabled):not(.prevMonthDay):not(.nextMonthDay)")
    glxavor_ej = (By.CSS_SELECTOR, ".inner-content__back.fb.fs18.sprite-b.pr")
    bajin_dropdown = (By.CSS_SELECTOR, '.pr.license-hqb-register form div:nth-child(3) span span.selection > span')
    bajinner = (By.CSS_SELECTOR, '.select2-results__option[aria-selected="false"]')
    jam_input = (By.CSS_SELECTOR, "form > div:nth-child(5) > span > span.selection > span")