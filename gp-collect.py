# start chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\selenum\ChromeProfile"
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time


def scrape_all_groups_english():
    chrome_options = Options()
    # Connects to the browser opened via CMD on port 9222
    chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

    try:
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()), options=chrome_options
        )
        print("Successfully connected to the browser.")

        # Navigate to the group joins page
        driver.get("https://www.facebook.com/groups/joins/")
        print("Waiting for the page to load...")
        time.sleep(5)

        # --- Enhanced Auto-Scroll Logic ---
        print("Starting infinite scroll to load all groups. Please wait...")
        last_height = driver.execute_script("return document.body.scrollHeight")

        scroll_attempts = 0
        while True:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(4)  # Wait for Facebook to load new content

            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                # Try one more time just in case of slow internet
                scroll_attempts += 1
                if scroll_attempts > 2:
                    break
            else:
                last_height = new_height
                scroll_attempts = 0
                print(f"Scrolling... Current Page Height: {new_height}")

        # --- Data Collection ---
        print("Scrolling finished. Extracting group names and links...")

        # Finding group links using a specific XPath
        groups = driver.find_elements(
            By.XPATH, "//a[contains(@href, '/groups/') and @role='link']"
        )

        group_list = []
        seen_links = set()

        for group in groups:
            try:
                name = group.text.strip()
                # Cleaning the URL to remove tracking parameters
                link = group.get_attribute("href").split("?")[0]

                # Filters to ensure we only get valid group links
                if (
                    name
                    and "/groups/" in link
                    and "profile.php" not in link
                    and link not in seen_links
                ):
                    # Check if it's a specific group ID/Name link
                    path_parts = link.rstrip("/").split("/")
                    if path_parts[-1] != "groups" and path_parts[-1] != "joins":
                        group_list.append({"Group Name": name, "Group Link": link})
                        seen_links.add(link)
            except Exception:
                continue

        # --- Save Data to Excel ---
        if group_list:
            df = pd.DataFrame(group_list)
            # Remove potential duplicates based on link
            df.drop_duplicates(subset=["Group Link"], keep="first", inplace=True)

            file_name = "facebook_groups_all.xlsx"
            df.to_excel(file_name, index=False)
            print(f"\nSuccess! Total {len(df)} groups found.")
            print(f"Data saved to: {file_name}")
        else:
            print(
                "\nNo groups found. Please make sure you are on the 'Your Groups' page."
            )

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    scrape_all_groups_english()
