# start chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\selenum\ChromeProfile"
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

# ================= CONFIGURATION =================
POST_CONTENT = """
# CONTACT: WhatsApp / Messenger — 01950527000

TUITION ID: TUD1010
CLASS: 9 (EV)
SUBJECTS: SCIENCE + MATH
DAYS: 3 DAYS/WEEK
SALARY: 10,000 BDT
LOCATION: SHANTIBAG, PANIR PUMP
TUTOR PREFERENCE: FEMALE

---

TUITION ID: TUD1011
CLASS: 6
DAYS: 5 DAYS/WEEK
SALARY: 5,000–6,000 BDT
LOCATION: SIGNBOARD, MATUAIL
TUTOR PREFERENCE: FEMALE
"""

GROUPS = [
    {"name": "Group 1", "url": "https://facebook.com/groups/2527487360940396"},
    {"name": "Dhanmondi", "url": "https://www.facebook.com/groups/bdtuitionwanted"},
    {
        "name": "Uttara/Basundhara",
        "url": "https://www.facebook.com/groups/689725098159219",
    },
    {"name": "General 1", "url": "https://www.facebook.com/groups/141876092134916"},
    {"name": "General 2", "url": "https://www.facebook.com/groups/1964390017154117"},
    {"name": "General 3", "url": "https://www.facebook.com/groups/medi.tution.media"},
    {"name": "General 4", "url": "https://www.facebook.com/groups/732708147085603"},
    {
        "name": "General for ID 1",
        "url": "https://www.facebook.com/groups/1260600067456212",
    },
    {"name": "General 5", "url": "https://www.facebook.com/groups/1253793838423140"},
    {"name": "Uttara", "url": "https://www.facebook.com/groups/1222174655274819"},
    {"name": "General 6", "url": "https://www.facebook.com/groups/dhakatuitionmedia1"},
    {"name": "Badda Rampura", "url": "https://www.facebook.com/groups/400337255285349"},
    {"name": "General 7", "url": "https://www.facebook.com/groups/322029874961131"},
    {"name": "Mirpur", "url": "https://www.facebook.com/groups/320216103362904"},
    {"name": "General 8", "url": "https://www.facebook.com/groups/needtutor"},
    {"name": "General 9", "url": "https://www.facebook.com/groups/191115091609902"},
    {
        "name": "Uttara Share 1",
        "url": "https://www.facebook.com/share/qjzUkMP3VE6VxCPz/?mibextid=C7JYKg",
    },
    {
        "name": "General Share 1",
        "url": "https://www.facebook.com/share/eSNJbttXB6NFxWrW/?mibextid=C7JYKg",
    },
    {
        "name": "Uttara Share 2",
        "url": "https://www.facebook.com/share/UKYXZuMLKi5n8ncj/?mibextid=C7JYKg",
    },
    {
        "name": "Uttara Share 3",
        "url": "https://www.facebook.com/share/DbXT9A5AoRWfjVnG/?mibextid=C7JYKg",
    },
    {
        "name": "Uttara Share 4",
        "url": "https://www.facebook.com/share/hSyoAFP4eifp9H5o/?mibextid=C7JYKg",
    },
    {
        "name": "General for ID 2",
        "url": "https://www.facebook.com/share/zfnkgWRN8dwvpkRj/?mibextid=C7JYKg",
    },
    {
        "name": "General for ID 3",
        "url": "https://www.facebook.com/share/3oEQxSRBGm76uphZ/?mibextid=C7JYKg",
    },
    {
        "name": "Dhanmondi Mohammadpur",
        "url": "https://www.facebook.com/share/T2W9aQf9DShvor2C/?mibextid=C7JYKg",
    },
    {
        "name": "Mohammadpur",
        "url": "https://www.facebook.com/share/PMoQDLGAB3KTbqjk/?mibextid=C7JYKg",
    },
    {
        "name": "General Share 2",
        "url": "https://www.facebook.com/share/QuEN9XChiuJsDKsA/?mibextid=C7JYKg",
    },
    {
        "name": "General Share 3",
        "url": "https://www.facebook.com/share/FNFyGHJqm7X5bK5Y/?mibextid=C7JYKg",
    },
    {
        "name": "General for ID 4",
        "url": "https://www.facebook.com/share/Pytdm69oHo5EH8Yw/?mibextid=C7JYKg",
    },
    {"name": "Jatrabari", "url": "https://www.facebook.com/groups/1080754619431668/"},
    {
        "name": "Rampura Badda",
        "url": "https://www.facebook.com/groups/905327673949130/",
    },
    {"name": "Badda", "url": "https://www.facebook.com/groups/472019874535762/"},
    {"name": "Banasree", "url": "https://www.facebook.com/groups/376879653900412/"},
    {"name": "Farmgate", "url": "https://www.facebook.com/groups/236690355225146/"},
    {"name": "Mugdha", "url": "https://www.facebook.com/groups/1361779167968278/"},
    {"name": "Malibag", "url": "https://www.facebook.com/groups/357119933066425/"},
    {"name": "Khilgao", "url": "https://www.facebook.com/groups/202455737468825/"},
    {
        "name": "Mohammadpur Group 2",
        "url": "https://www.facebook.com/groups/2761376667502138/",
    },
    {
        "name": "Dhanmondi Group 2",
        "url": "https://www.facebook.com/groups/4770666676322539/",
    },
    {"name": "General 10", "url": "https://www.facebook.com/groups/1894439970587508/"},
    {
        "name": "Basundhara Uttara",
        "url": "https://www.facebook.com/groups/2501066293389216/",
    },
    {
        "name": "Uttara Tuition Media",
        "url": "https://www.facebook.com/groups/141876092134916/",
    },
    {"name": "General 11", "url": "https://www.facebook.com/groups/3671127973212030/"},
    {
        "name": "Uttara Group 1",
        "url": "https://www.facebook.com/groups/3267946450150096/",
    },
    {
        "name": "Uttara Group 2",
        "url": "https://www.facebook.com/groups/178563319396631/",
    },
    {
        "name": "Mirpur Group 1",
        "url": "https://www.facebook.com/groups/557873745189856/",
    },
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/1956662341316126/",
    },
    {"name": "General 12", "url": "https://www.facebook.com/groups/764717818430785/"},
    {"name": "General 13", "url": "https://www.facebook.com/groups/356990021144435/"},
    {"name": "Azimpur 1", "url": "https://www.facebook.com/groups/307637977867155/"},
    {"name": "Azimpur 2", "url": "https://www.facebook.com/groups/549749266888945/"},
    {"name": "Azimpur 3", "url": "https://www.facebook.com/groups/6417586478356109/"},
    {
        "name": "General for ID 5",
        "url": "https://www.facebook.com/groups/1260600067456212/",
    },
]

DELAY_BETWEEN_POSTS = 1  # স্প্যাম রোধে সময় একটু বাড়িয়ে ৪৫ সেকেন্ড করা হলো


# ================= SETUP DRIVER =================
def setup_driver():
    options = Options()
    # ক্রোমকে রিমোট ডিবাগিং মোডে কানেক্ট করা
    options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

    # সার্ভিস সেটআপ
    service = Service(ChromeDriverManager().install())

    try:
        driver = webdriver.Chrome(service=service, options=options)
        return driver
    except Exception as e:
        print("\n[!] ERROR: Chrome is not open in debug mode!")
        print("Please run the CMD command first to open Chrome.")
        return None


# ================= CORE LOGIC =================
def start_automation():
    driver = setup_driver()
    if not driver:
        return

    wait = WebDriverWait(driver, 1)
    print(f"--- Automation Started ---")

    try:
        for idx, group in enumerate(GROUPS):
            print(f"[{idx+1}/{len(GROUPS)}] Posting to: {group['name']}")

            driver.get(group["url"])
            time.sleep(random.randint(1, 2))

            try:
                # ১. পোস্ট বক্স ট্রিগার করা
                # ফেসবুকের নতুন লেআউট অনুযায়ী মাল্টিপল অপশন রাখা হয়েছে
                post_trigger_xpath = "//div[@role='button']//span[contains(text(), 'Write something') or contains(text(), 'কিছু লিখুন') or contains(text(), 'Create a public post')]"
                trigger = wait.until(
                    EC.element_to_be_clickable((By.XPATH, post_trigger_xpath))
                )
                driver.execute_script("arguments[0].click();", trigger)
                time.sleep(1)

                # ২. টেক্সট পেস্ট করা
                pyperclip.copy(POST_CONTENT)
                active_element = driver.switch_to.active_element
                # কন্ট্রোল+এ দিয়ে আগের টেক্সট থাকলে মুছে ফেলা এবং পেস্ট করা
                active_element.send_keys(Keys.CONTROL, "a")
                active_element.send_keys(Keys.BACKSPACE)
                active_element.send_keys(Keys.CONTROL, "v")
                time.sleep(1)

                # ৩. পোস্ট বাটনে ক্লিক
                post_btn_xpath = "//div[@aria-label='Post' or @aria-label='পোস্ট' or @role='button']//span[text()='Post' or text()='পোস্ট']"
                post_button = wait.until(
                    EC.element_to_be_clickable((By.XPATH, post_btn_xpath))
                )
                driver.execute_script("arguments[0].click();", post_button)

                print(f"   Successfully posted in {group['name']}")
                time.sleep(1)

            except Exception as e:
                print(
                    f"   [!] Could not post in {group['name']}. Possible reasons: Privacy, Group Rules, or Layout Change."
                )

            if idx < len(GROUPS) - 1:
                wait_time = DELAY_BETWEEN_POSTS + random.randint(1, 2)
                print(f"   Waiting {wait_time}s for next group...\n")
                time.sleep(wait_time)

    except Exception as main_e:
        print(f"Fatal Error: {main_e}")
    finally:
        print("\n--- All Tasks Finished ---")


if __name__ == "__main__":
    start_automation()
