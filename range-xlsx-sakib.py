# start chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\selenum\ChromeProfile"
import time
import random
import pyperclip
import pandas as pd
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from post import POST_CONTENT


# --- সিরিয়াল নম্বর সেট করুন ---
START_FROM_SERIAL = 1
END_AT_SERIAL = 100
DELAY_BETWEEN_POSTS = 20


# ================= LOAD DATA FROM EXCEL =================
def load_groups_from_excel(filename="facebook_groups_infinity_page.xlsx"):
    try:
        base_path = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_path, filename)

        if not os.path.exists(file_path):
            print(f"\n[!] Error: '{filename}' ফাইলটি পাওয়া যায়নি!")
            return []

        df = pd.read_excel(file_path)

        if "Group Name" in df.columns and "Link" in df.columns:
            df = df.rename(columns={"Group Name": "name", "Link": "url"})
        else:
            print("\n[!] Error: এক্সেলে কলামের নাম 'Group Name' এবং 'Link' হতে হবে!")
            return []

        return df.to_dict("records")
    except Exception as e:
        print(f"\n[!] Excel Error: {e}")
        return []


# ================= SETUP DRIVER =================
def setup_driver():
    options = Options()
    options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    try:
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        return driver
    except Exception as e:
        print("\n[!] ERROR: Chrome ওপেন নেই!")
        return None


# ================= CORE LOGIC =================
def start_automation():
    groups = load_groups_from_excel("group.xlsx")
    if not groups:
        return

    driver = setup_driver()
    if not driver:
        return

    wait = WebDriverWait(driver, 5)

    start_idx = START_FROM_SERIAL - 1
    end_idx = END_AT_SERIAL

    if start_idx < 0:
        start_idx = 0
    if end_idx > len(groups):
        end_idx = len(groups)

    print(f"\n--- Automation Started ---")
    print(f"Range: Serial {START_FROM_SERIAL} to {END_AT_SERIAL}")
    print(f"Total Target Groups: {end_idx - start_idx}")

    try:
        for idx in range(start_idx, end_idx):
            group = groups[idx]
            group_name = group["name"]
            group_url = group["url"]

            if pd.isna(group_url):
                continue

            print(f"[{idx+1}/{len(groups)}] Posting to: {group_name}")

            try:
                driver.get(group_url)
                time.sleep(random.randint(5, 7))

                post_trigger_xpath = "//div[@role='button']//span[contains(text(), 'Write something') or contains(text(), 'কিছু লিখুন') or contains(text(), 'Create a public post')]"
                trigger = wait.until(
                    EC.element_to_be_clickable((By.XPATH, post_trigger_xpath))
                )
                driver.execute_script("arguments[0].click();", trigger)
                time.sleep(10)

                pyperclip.copy(POST_CONTENT)
                active_element = driver.switch_to.active_element
                active_element.send_keys(Keys.CONTROL, "a")
                active_element.send_keys(Keys.BACKSPACE)
                active_element.send_keys(Keys.CONTROL, "v")
                time.sleep(7)

                post_btn_xpath = "//div[@aria-label='Post' or @aria-label='পোস্ট' or @role='button']//span[text()='Post' or text()='পোস্ট']"
                post_button = wait.until(
                    EC.element_to_be_clickable((By.XPATH, post_btn_xpath))
                )
                driver.execute_script("arguments[0].click();", post_button)

                print(f"   ✅ Success: {group_name}")

            except Exception as e:
                print(f"   [!] Failed: {group_name}")

            if idx < end_idx - 1:
                wait_time = DELAY_BETWEEN_POSTS + random.randint(5, 7)
                print(f"   Next post in {wait_time}s...\n")
                time.sleep(wait_time)

    except Exception as main_e:
        print(f"Fatal Error: {main_e}")
    finally:
        print("\n--- Process Finished ---")


if __name__ == "__main__":
    start_automation()
