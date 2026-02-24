import time
import random
import pyperclip
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# ================= Post Content =================

POST_CONTENT = """
**Tuition ID:** TUD0985
**Class:** 6 (English Medium)
**Subjects:** Physics, Chemistry, Math
**Days:** 4 days/week
**Salary:** 8,000–9,000 BDT

**Location:** 27, Shantinagar, Pir Shaheb er Goli
**Tutor Preference:** Female (O/A Level background required)
**Time:** 4:00 PM

**Contact:** 01950527000 / Messenger
"""

# ================= Image =================
IMAGE_PATH = r"D:/T-media project/img/t-available.jpeg"

GROUPS = [
    {"name": "G1", "url": "https://facebook.com/groups/1185520076628511/"},
    {"name": "G2", "url": "https://facebook.com/groups/985512734639731/"},
    {"name": "G3", "url": "https://facebook.com/groups/3801734296801741/"},
    {"name": "G4", "url": "https://facebook.com/groups/1009931195526634/"},
    {"name": "G5", "url": "https://facebook.com/groups/1640267896965746/"},
]

DELAY_BETWEEN_POSTS = 10

# ================= DRIVER =================


def setup_driver():
    options = Options()
    options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    service = Service(ChromeDriverManager().install())

    try:
        driver = webdriver.Chrome(service=service, options=options)
        return driver
    except Exception:
        print("[!] Chrome debug mode এ চালু নেই!")
        return None


# ================= MAIN LOGIC =================


def start_automation():
    driver = setup_driver()
    if not driver:
        return

    wait = WebDriverWait(driver, 5)
    print("\n--- Automation Started ---\n")

    for idx, group in enumerate(GROUPS):
        print(f"[{idx+1}/{len(GROUPS)}] Posting to {group['name']}")

        driver.get(group["url"])
        time.sleep(random.randint(3, 5))

        try:
            # 1️⃣ Open post box
            post_box_xpath = (
                "//div[@role='button']//span[contains(text(),'Write') or "
                "contains(text(),'কিছু লিখুন') or contains(text(),'Create')]"
            )
            post_box = wait.until(
                EC.element_to_be_clickable((By.XPATH, post_box_xpath))
            )
            driver.execute_script("arguments[0].click();", post_box)
            time.sleep(2)

            # 2️⃣ Paste text
            pyperclip.copy(POST_CONTENT)
            active = driver.switch_to.active_element
            active.send_keys(Keys.CONTROL, "a")
            active.send_keys(Keys.BACKSPACE)
            active.send_keys(Keys.CONTROL, "v")
            time.sleep(2)

            # 3️⃣ Click Photo/Video button
            try:
                photo_btn = wait.until(
                    EC.element_to_be_clickable(
                        (
                            By.XPATH,
                            "//div[@aria-label='Photo/video' or @aria-label='ছবি/ভিডিও']",
                        )
                    )
                )
                driver.execute_script("arguments[0].click();", photo_btn)
                time.sleep(2)

                # Facebook creates multiple file inputs – last one is active
                file_inputs = driver.find_elements(By.XPATH, "//input[@type='file']")
                file_inputs[-1].send_keys(IMAGE_PATH)
                time.sleep(7)

            except Exception:
                print("   [!] Image upload failed")

            # 4️⃣ Click Post
            post_btn_xpath = (
                "//div[@aria-label='Post' or @aria-label='পোস্ট' or @role='button']"
                "//span[text()='Post' or text()='পোস্ট']"
            )
            post_btn = wait.until(
                EC.element_to_be_clickable((By.XPATH, post_btn_xpath))
            )
            driver.execute_script("arguments[0].click();", post_btn)

            print(f"   ✅ Successfully posted in {group['name']}")
            time.sleep(5)

        except Exception as e:
            print(f"   ❌ Failed in {group['name']}")

        if idx < len(GROUPS) - 1:
            wait_time = DELAY_BETWEEN_POSTS + random.randint(3, 5)
            print(f"   Waiting {wait_time}s...\n")
            time.sleep(wait_time)

    print("\n--- All Tasks Finished ---")


# ================= RUN =================

if __name__ == "__main__":
    start_automation()
