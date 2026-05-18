import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

def scrape_company_data():

    url = "https://www.instafinancials.com/company/cblc-multitrade-private-limited-U52190MH2013PTC245326"

    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(options=options)
    driver.get(url)
    time.sleep(6)

    data = {}

    try:
        text = driver.find_element(By.TAG_NAME, "body").text

        # Company Name
        name = re.search(r"(CBLC MULTITRADE PRIVATE LIMITED)", text)
        if name:
            data["company_name"] = name.group(1)

        # CIN
        cin = re.search(r"(U\d{5}[A-Z]{2}\d{4}PTC\d+)", text)
        if cin:
            data["cin"] = cin.group(1)

        # Status
        status = re.search(r"Company Status\s*(\w+)", text)
        if status:
            data["status"] = status.group(1)

        # Incorporation Date
        inc = re.search(r"incorporated on (\d{2} \w{3} \d{4})", text)
        if inc:
            data["incorporation_date"] = inc.group(1)

        # Industry
        industry = re.search(r"Industry\s*(.+)", text)
        if industry:
            data["industry"] = industry.group(1).strip()

        # Address
        address = re.search(r"registered address of .* is (.+?India)", text, re.IGNORECASE)
        if address:
            data["address"] = address.group(1)

        # Capital
        cap = re.search(r"authorized share capital is ₹([\d,]+)", text)
        if cap:
            data["authorized_capital"] = int(cap.group(1).replace(",", ""))

        paid = re.search(r"paid up capital is ₹([\d,]+)", text)
        if paid:
            data["paid_up_capital"] = int(paid.group(1).replace(",", ""))

        # AGM
        agm = re.search(r"AGM.*?(\d{2} \w{3} \d{4})", text)
        if agm:
            data["agm_date"] = agm.group(1)

        # Balance Sheet
        bs = re.search(r"balance sheet was last filed on (\d{2} \w{3} \d{4})", text)
        if bs:
            data["balance_sheet_date"] = bs.group(1)

        # Email
        email = re.search(r"[\w\.-]+@[\w\.-]+", text)
        if email:
            data["email"] = email.group(0)

    except Exception as e:
        data["error"] = str(e)

    driver.quit()
    return data