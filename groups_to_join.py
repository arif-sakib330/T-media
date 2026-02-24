# start chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\selenum\ChromeProfile"
import pandas as pd
import time
import random
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def auto_join_by_range(excel_file, start_row, end_row):
    chrome_options = Options()

    # Disable images and optimize speed
    # ইমেজ লোড বন্ধ করা হয়েছে যাতে স্পিড বাড়ে
    prefs = {"profile.managed_default_content_settings.images": 2}
    chrome_options.add_experimental_option("prefs", prefs)
    chrome_options.page_load_strategy = "eager"

    # Connect to existing Chrome window
    # আপনার ওপেন থাকা ব্রাউজারে কানেক্ট হবে
    chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

    try:
        df = pd.read_excel(excel_file)

        # Slicing the dataframe by range
        # এক্সেলের নির্দিষ্ট রেঞ্জ ফিল্টার করা হচ্ছে
        group_links = df["Group Link"].iloc[start_row:end_row].tolist()

        if not group_links:
            print("No links found in the given range!")
            return

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()), options=chrome_options
        )

        print(f"--- Process started for range {start_row} to {end_row} ---")

        for i, link in enumerate(group_links):
            # Calculating current row number
            # বর্তমান সারির নম্বর হিসাব করা হচ্ছে
            current_index = start_row + i
            try:
                print(f"[{current_index}] Navigating to: {link}")
                driver.get(link)

                # Check if already a member to save time
                # অলরেডি জয়েন থাকলে স্কিপ করবে
                check_xpath = "//div[@aria-label='Joined'] | //div[@aria-label='Invite'] | //span[text()='Joined']"
                already_in = driver.find_elements(By.XPATH, check_xpath)

                if already_in:
                    print(f"--> Skipping: Already a member.")
                    continue

                # Finding the Join Button
                # জয়েন বাটন খোঁজা হচ্ছে
                join_xpath = "//div[@aria-label='Join group'] | //div[@aria-label='Join Group'] | //span[text()='Join Group']"
                wait = WebDriverWait(driver, 5)

                try:
                    button = wait.until(
                        EC.element_to_be_clickable((By.XPATH, join_xpath))
                    )
                    button.click()
                    print(f"--> Success: Clicked Join.")

                    # Random delay for safety
                    # ফেসবুক আইডি নিরাপদ রাখতে বিরতি
                    time.sleep(random.randint(8, 12))
                except:
                    print(f"--> Status: Join button not found or already requested.")

            except Exception as e:
                print(f"--> Error at index {current_index}: {link}")
                continue

        print("\nRange processing completed!")

    except Exception as e:
        print(f"Global Error: {e}")


if __name__ == "__main__":
    file_path = "facebook_groups_infinity_page.xlsx"

    # Change these numbers to control the range
    # নিচের নম্বর দুটি পরিবর্তন করে রেঞ্জ সেট করুন
    START = 0  # এখান থেকে শুরু (শুরু ০ থেকে)
    END = 586  # এখানে শেষ

    auto_join_by_range(file_path, START, END)
