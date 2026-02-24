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
Only WhatsApp --- 01950527000

Class: 12 (HSC-26)
Subjects: Biology, Chemistry
Days: 3 days/week
Salary: 6000
Location: Kuril, Moissan Bari, AlUB Road
 Preference: Medical student (male)
"""

GROUPS = [
    {"name": "Mirpur", "url": "https://www.facebook.com/groups/742103177044483"},
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/3587817844768403",
    },
    {"name": "Mirpur for ID", "url": "https://www.facebook.com/groups/619437658833019"},
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/1188561447925576",
    },
    {"name": "Mirpur for ID", "url": "https://www.facebook.com/groups/973035166188013"},
    {"name": "Mirpur for ID", "url": "https://www.facebook.com/groups/596132304935626"},
    {"name": "Mirpur for ID", "url": "https://www.facebook.com/groups/773835038511548"},
    {"name": "Mirpur for ID", "url": "https://www.facebook.com/groups/797067431907307"},
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/3430960900490890",
    },
    {"name": "Mirpur for ID", "url": "https://www.facebook.com/groups/708017783789873"},
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/1476013889845085",
    },
    {"name": "Mirpur for ID", "url": "https://www.facebook.com/groups/467336221956166"},
    {"name": "Mirpur for ID", "url": "https://www.facebook.com/groups/568102214900123"},
    {"name": "Mirpur for ID", "url": "https://www.facebook.com/groups/165395419839454"},
    {"name": "Mirpur for ID", "url": "https://www.facebook.com/groups/210323516053132"},
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/TuitioninMohammadpur",
    },
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/1769744473358895",
    },
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/1395145601726285",
    },
    {"name": "Mirpur for ID", "url": "https://www.facebook.com/groups/175660914492773"},
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/1188561447925576",
    },
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/bdtuition.agency",
    },
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/3671127973212030",
    },
    {
        "name": "Mirpur for ID",
        "url": "https://www.facebook.com/groups/mohammadpurtuitionzone",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/742103177044483",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/1395145601726285",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/764717818430785",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/4158298814267452",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/1589420731455490",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/24438975772389724",
    },
    {
        "name": "MMohammadpur for ID",
        "url": "https://www.facebook.com/groups/2910768212402849",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/2031472647155215",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/194681084649553",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/1417428812159063",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/tuitiondhakacity",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/1802350650031849",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/bashundhara.tuitionking",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/4658419744263268",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/1118143588879495",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/312731139280201",
    },
    {
        "name": "Mohammadpurfor ID",
        "url": "https://www.facebook.com/groups/528607337636449",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/tuitionappbd",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/634856713642476",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/tuitionwantedgroup",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/privatetutorsbd",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/buettutortuition",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/2106457216062066",
    },
    {
        "name": "Mohammadpurur Group 1",
        "url": "https://www.facebook.com/groups/1360833141531226",
    },
    {
        "name": "Mohammadpur for ID",
        "url": "https://www.facebook.com/groups/3587817844768403",
    },
]

DELAY_BETWEEN_POSTS = 30  # স্প্যাম রোধে সময় একটু বাড়িয়ে ৪৫ সেকেন্ড করা হলো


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

    wait = WebDriverWait(driver, 5)
    print(f"--- Automation Started ---")

    try:
        for idx, group in enumerate(GROUPS):
            print(f"[{idx+1}/{len(GROUPS)}] Posting to: {group['name']}")

            driver.get(group["url"])
            time.sleep(random.randint(5, 7))

            try:
                # ১. পোস্ট বক্স ট্রিগার করা
                # ফেসবুকের নতুন লেআউট অনুযায়ী মাল্টিপল অপশন রাখা হয়েছে
                post_trigger_xpath = "//div[@role='button']//span[contains(text(), 'Write something') or contains(text(), 'কিছু লিখুন') or contains(text(), 'Create a public post')]"
                trigger = wait.until(
                    EC.element_to_be_clickable((By.XPATH, post_trigger_xpath))
                )
                driver.execute_script("arguments[0].click();", trigger)
                time.sleep(5)

                # ২. টেক্সট পেস্ট করা
                pyperclip.copy(POST_CONTENT)
                active_element = driver.switch_to.active_element
                # কন্ট্রোল+এ দিয়ে আগের টেক্সট থাকলে মুছে ফেলা এবং পেস্ট করা
                active_element.send_keys(Keys.CONTROL, "a")
                active_element.send_keys(Keys.BACKSPACE)
                active_element.send_keys(Keys.CONTROL, "v")
                time.sleep(5)

                # ৩. পোস্ট বাটনে ক্লিক
                post_btn_xpath = "//div[@aria-label='Post' or @aria-label='পোস্ট' or @role='button']//span[text()='Post' or text()='পোস্ট']"
                post_button = wait.until(
                    EC.element_to_be_clickable((By.XPATH, post_btn_xpath))
                )
                driver.execute_script("arguments[0].click();", post_button)

                print(f"   Successfully posted in {group['name']}")
                time.sleep(5)

            except Exception as e:
                print(
                    f"   [!] Could not post in {group['name']}. Possible reasons: Privacy, Group Rules, or Layout Change."
                )

            if idx < len(GROUPS) - 1:
                wait_time = DELAY_BETWEEN_POSTS + random.randint(5, 7)
                print(f"   Waiting {wait_time}s for next group...\n")
                time.sleep(wait_time)

    except Exception as main_e:
        print(f"Fatal Error: {main_e}")
    finally:
        print("\n--- All Tasks Finished ---")


if __name__ == "__main__":
    start_automation()
