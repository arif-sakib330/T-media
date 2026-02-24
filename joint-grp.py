# start chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\selenum\ChromeProfile"
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

280
# 1. Excel File Setup
file_name = "facebook_groups_infinity_page.xlsx"
current_dir = os.path.dirname(os.path.abspath(__file__))
excel_path = os.path.join(current_dir, file_name)

# 2. Connect to Visible Chrome Window
chrome_options = Options()
chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

try:
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()  # Makes the window big
    print("Connected! You can watch the action in your Chrome window now.")
except Exception as e:
    print("Error: Make sure Chrome is open in Debugging Mode first!")
    exit()


def join_fb_groups():
    try:
        # 3. Read Excel Data
        df = pd.read_excel(excel_path)
        # Taking links from Column B
        links = df.iloc[:, 1].dropna().tolist()
        print(f"Total {len(links)} links found. Starting automation...")
    except Exception as e:
        print(f"Excel Error: {e}")
        return

    for index, link in enumerate(links):
        link = str(link).strip()

        # 4. Filter: Skip non-group links
        if "facebook.com/groups/" not in link or any(
            x in link for x in ["feed", "discover"]
        ):
            print(f"Skipping: {link} (Not a valid group link)")
            continue

        try:
            print(f"Current Task ({index+1}/{len(links)}): {link}")

            # Open the link in the browser you are watching
            driver.get(link)
            time.sleep(1)  # Wait for page to load

            wait = WebDriverWait(driver, 1)

            # 5. Looking for the 'Join' Button
            join_selectors = [
                "//div[@aria-label='Join Group']",
                "//div[@aria-label='গ্রুপে যোগ দিন']",
                "//span[contains(text(), 'Join Group')]",
                "//span[contains(text(), 'গ্রুপে যোগ দিন')]",
            ]

            found = False
            for selector in join_selectors:
                try:
                    button = wait.until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )

                    # Highlight the button with a RED border before clicking
                    driver.execute_script(
                        "arguments[0].style.border='5px solid red'", button
                    )
                    time.sleep(1)  # Pause for a second so you can see it

                    button.click()
                    found = True
                    print(f"Successfully clicked Join on: {link}")
                    break
                except:
                    continue

            if not found:
                # Check status if button is missing
                page_text = driver.page_source
                if (
                    "Joined" in page_text
                    or "Invite" in page_text
                    or "ইতিমধ্যে যোগ দিয়েছেন" in page_text
                ):
                    print("Result: Already a member.")
                elif "Pending" in page_text or "Cancel Request" in page_text:
                    print("Result: Request is already pending.")
                else:
                    print("Result: Join button not found (Private or Link issue).")

            # 6. Safety Pause
            print("Waiting 1 seconds before the next move...")
            time.sleep(1)

        except Exception as e:
            print(f"Something went wrong with this link: {link}")


if __name__ == "__main__":
    join_fb_groups()
