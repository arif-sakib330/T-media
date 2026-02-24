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
Contact: 01950527000 / Messenger 

🔹 Tuition ID: TUD0986
Class: 9 (EV)
Subject: Commerce
Days: 4 days/week
Salary: 5,000 BDT
Location: Tajmohol Road, Mohammadpur
Tutor Preference: Female


🔹 Tuition ID: TUD0987
Class: 7
Subjects: Math, English, Bangla Grammar
Days: 4 days/week
Salary: 4,500 BDT
Location: Mohammadpur, Bosila City House
Tutor Preference: Female
Time: Afternoon


🔹 Tuition ID: TUD0988
Class: 7 (EV)
Subjects: English, Math
Days: 4 days/week
Salary: Negotiable
Location: Uttara, Sector 11
Tutor Preference: Female


🔹 Tuition ID: TUD0990
Class: 9
Subjects: Physics, Math, Higher Math
Days: 3 days/week
Salary: 6,000–7,000 BDT
Location: Kazipara Metro Station, Mirpur
Tutor Preference: Male


🔹 Tuition ID: TUD0991
Class: O Level
Subject: Math-D
Days: 4 days/week
Salary: 5,000 BDT
Location: Paltan, Bijoynagar
Tutor Preference: Female
Time: 8:00 AM


🔹 Tuition ID: TUD0992
Class: 4 (EV)
Subjects: All
Days: 5 days/week
Salary: 6,000 BDT
Location: Mirpur 12, DOHS
Tutor Preference: Female
Time: After Maghrib


🔹 Tuition ID: TUD0993 (a)
Class: 2 (EV)
Subjects: All
Days: 5 days/week
Salary: 3,000 BDT
Location: Kochukhet, Dhaka Cantonment
Tutor Preference: Female
Duration: 1.5 hours


🔹 Tuition ID: TUD0993 (b)
Class: 4 (EV)
Subjects: All
Days: 5 days/week
Salary: 3,000 BDT
Location: Kochukhet, Dhaka Cantonment
Tutor Preference: Female
Duration: 1.5 hours

🔹 Tuition ID: TUD0994
Class: 4 & 3
Subjects: All
Days: 5 days/week
Salary: 8,000 BDT
Location: West Nakhal Para
Tutor Preference: Male
Time: 5:00 PM
Note: Strict tutor needed


🔹 Tuition ID: TUD0995
Class: 6
Subjects: All
Days: 5 days/week
Salary: 3,000 BDT
Location: Khilgaon, C-Block
Tutor Preference: Female
Time: 9:00 AM
"""

# ================= Image =================
IMAGE_PATH = r"D:/T-media project/img/t-available.jpeg"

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

DELAY_BETWEEN_POSTS = 2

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

    wait = WebDriverWait(driver, 2)
    print("\n--- Automation Started ---\n")

    for idx, group in enumerate(GROUPS):
        print(f"[{idx+1}/{len(GROUPS)}] Posting to {group['name']}")

        driver.get(group["url"])
        time.sleep(random.randint(2, 3))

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
                time.sleep(5)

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
            time.sleep(3)

        except Exception as e:
            print(f"   ❌ Failed in {group['name']}")

        if idx < len(GROUPS) - 1:
            wait_time = DELAY_BETWEEN_POSTS + random.randint(2, 3)
            print(f"   Waiting {wait_time}s...\n")
            time.sleep(wait_time)

    print("\n--- All Tasks Finished ---")


# ================= RUN =================

if __name__ == "__main__":
    start_automation()
