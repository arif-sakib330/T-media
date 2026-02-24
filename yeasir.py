# start chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\selenum\ChromeProfile"
import time
import random
import pyperclip
import pandas as pd
import os
import urllib.parse  # WhatsApp URL এর জন্য
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from post import POST_CONTENT

# --- কনফিগারেশন ---
START_FROM_SERIAL = 2
END_AT_SERIAL = 100
DELAY_BETWEEN_POSTS = 1
WHATSAPP_NUMBER = "8801950527000"  # কান্ট্রি কোড সহ নম্বর


# ================= WHATSAPP NOTIFICATION =================
def send_whatsapp_notification(driver, message):
    try:
        encoded_msg = urllib.parse.quote(message)
        whatsapp_url = (
            f"https://web.whatsapp.com/send?phone={WHATSAPP_NUMBER}&text={encoded_msg}"
        )
        driver.get(whatsapp_url)
        # মেসেজ লোড হওয়ার জন্য সময় দিন
        wait = WebDriverWait(driver, 20)
        # সেন্ড বাটনের জন্য অপেক্ষা (এন্টার প্রেস করা হবে)
        time.sleep(10)
        active_element = driver.switch_to.active_element
        active_element.send_keys(Keys.ENTER)
        print(f"✅ WhatsApp Message Sent: {message}")
        time.sleep(5)
    except Exception as e:
        print(f"❌ WhatsApp Error: {e}")


# ================= LOAD DATA =================
def load_groups_from_excel(filename="group.xlsx"):
    try:
        base_path = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_path, filename)
        if not os.path.exists(file_path):
            print(f"\n[!] Error: '{filename}' পাওয়া যায়নি!")
            return []
        df = pd.read_excel(file_path)
        # কলাম নাম চেক এবং ফিক্স
        if "Group Name" in df.columns:
            df = df.rename(columns={"Group Name": "name"})
        if "Link" in df.columns:
            df = df.rename(columns={"Link": "url"})
        return df.to_dict("records")
    except Exception as e:
        print(f"Excel Error: {e}")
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

    wait = WebDriverWait(driver, 10)
    success_count = 0

    start_idx = START_FROM_SERIAL - 1
    end_idx = min(END_AT_SERIAL, len(groups))

    print(f"\n--- Automation Started ---")

    try:
        for idx in range(start_idx, end_idx):
            group = groups[idx]
            group_name = group.get("name", "Unknown")
            group_url = group.get("url")

            if pd.isna(group_url):
                continue
            print(f"[{idx+1}/{len(groups)}] Processing: {group_name}")

            try:
                driver.get(group_url)
                time.sleep(random.randint(5, 7))

                # --- ১. জয়েন করা আছে কি না চেক এবং জয়েন করা ---
                try:
                    join_xpath = "//span[contains(text(), 'Join Group') or contains(text(), 'গ্রুপে যোগ দিন')]"
                    join_button = driver.find_elements(By.XPATH, join_xpath)

                    if join_button:
                        print(f"   ⌛ Joining Group...")
                        driver.execute_script("arguments[0].click();", join_button[0])
                        time.sleep(10)  # জয়েন রিকোয়েস্ট প্রসেস হওয়ার সময়
                        driver.refresh()  # রিফ্রেশ করে পোস্ট অপশন খোঁজা
                        time.sleep(5)
                except:
                    pass  # অলরেডি জয়েন করা থাকতে পারে

                # --- ২. পোস্ট করা ---
                post_trigger_xpath = "//div[@role='button']//span[contains(text(), 'Write something') or contains(text(), 'কিছু লিখুন') or contains(text(), 'Create a public post')]"
                trigger = wait.until(
                    EC.element_to_be_clickable((By.XPATH, post_trigger_xpath))
                )
                driver.execute_script("arguments[0].click();", trigger)
                time.sleep(5)

                pyperclip.copy(POST_CONTENT)
                active_element = driver.switch_to.active_element
                active_element.send_keys(Keys.CONTROL, "v")
                time.sleep(5)

                post_btn_xpath = "//div[@aria-label='Post' or @aria-label='পোস্ট' or @role='button']//span[text()='Post' or text()='পোস্ট']"
                post_button = wait.until(
                    EC.element_to_be_clickable((By.XPATH, post_btn_xpath))
                )
                driver.execute_script("arguments[0].click();", post_button)

                print(f"   ✅ Success: {group_name}")
                success_count += 1
                time.sleep(DELAY_BETWEEN_POSTS)

            except Exception as e:
                print(f"   [!] Skipped/Failed: {group_name}")

        # --- ৩. সব শেষ হলে WhatsApp এ মেসেজ পাঠানো ---
        final_msg = f"সালাম! আপনার ফেসবুক অটোমেশন শেষ হয়েছে। মোট {success_count} টি গ্রুপে পোস্ট করা হয়েছে।"
        send_whatsapp_notification(driver, final_msg)

    except Exception as main_e:
        print(f"Fatal Error: {main_e}")
    finally:
        print("\n--- Process Finished ---")


if __name__ == "__main__":
    start_automation()
