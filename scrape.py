<<<<<<< HEAD
import time
import re
import requests
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

def scrape_google_maps(url, max_results=30):
    """
    Automates scrolling through Google Maps search results and extracts listing details.
    """
    listings = []
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        # FIX: Changed from 'networkidle' to 'domcontentloaded' with a 60s timeout
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
        except Exception as e:
            print(f"Navigation error: {e}")
            browser.close()
            return listings

        time.sleep(4) # Give extra time for the sidebar feed to render

        # Locate the scrollable sidebar container
        sidebar_selector = 'div[role="feed"]'
        try:
            page.wait_for_selector(sidebar_selector, timeout=15000)
        except Exception:
            print("Could not locate the search results feed container.")
            browser.close()
            return listings

        # Scroll down to load desired number of results
        previous_height = 0
        scroll_attempts = 0
        while len(page.locator('div[role="feed"] > div').all()) < max_results and scroll_attempts < 10:
            page.evaluate(f"document.querySelector('{sidebar_selector}').scrollTop += 1000;")
            time.sleep(2)
            current_height = page.evaluate(f"document.querySelector('{sidebar_selector}').scrollTop")
            if current_height == previous_height:
                scroll_attempts += 1
            else:
                scroll_attempts = 0
            previous_height = current_height

        # Extract cards
        cards = page.locator('div[role="feed"] > div').all()

        for card in cards:
            try:
                # Find link element inside the card
                link_el = card.locator('a[href*="/maps/place/"]').first
                if not link_el.count():
                    continue

                maps_link = link_el.get_attribute('href') or "no"
                name = link_el.get_attribute('aria-label') or "no"

                # Extract card text to find phone and website links
                card_text = card.inner_text()
                lines = [line.strip() for line in card_text.split('\n') if line.strip()]

                # Website URL detection from card buttons/links
                website = "no"
                website_el = card.locator('a[aria-label*="website"], a[data-value="Website"]').first
                if website_el.count():
                    website = website_el.get_attribute('href') or "no"

                # Phone detection via regex on text block
                phone_match = re.search(r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', card_text)
                phone = phone_match.group(0) if phone_match else "no"

                # Extract basic address/location line
                location = "Hopewell, VA"
                for line in lines:
                    if any(term in line for term in ["St", "Ave", "Rd", "Blvd", "Dr", "Lane", "VA"]):
                        location = line
                        break

                listings.append({
                    "name": name,
                    "phone": phone,
                    "location": location,
                    "maps_link": maps_link,
                    "website": website
                })

                if len(listings) >= max_results:
                    break

            except Exception:
                continue

        browser.close()

    return listings

def scrape_website_contact_info(website_url):
    """
    Visits a business website to extract email addresses.
    """
    if not website_url or website_url == "no":
        return "no", "no"
    
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        response = requests.get(website_url, headers=headers, timeout=5)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            text = soup.get_text()

            # Regex pattern for email extraction
            emails = set(re.findall(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', text))
            valid_emails = [e for e in emails if not e.endswith(('.png', '.jpg', '.jpeg', '.svg', '.gif', '.webp', '.css', '.js'))]
            email_str = ", ".join(valid_emails) if valid_emails else "no"

            return email_str, "no"
    except Exception:
        pass
    
=======
import time
import re
import requests
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

def scrape_google_maps(url, max_results=30):
    """
    Automates scrolling through Google Maps search results and extracts listing details.
    """
    listings = []
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        # FIX: Changed from 'networkidle' to 'domcontentloaded' with a 60s timeout
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
        except Exception as e:
            print(f"Navigation error: {e}")
            browser.close()
            return listings

        time.sleep(4) # Give extra time for the sidebar feed to render

        # Locate the scrollable sidebar container
        sidebar_selector = 'div[role="feed"]'
        try:
            page.wait_for_selector(sidebar_selector, timeout=15000)
        except Exception:
            print("Could not locate the search results feed container.")
            browser.close()
            return listings

        # Scroll down to load desired number of results
        previous_height = 0
        scroll_attempts = 0
        while len(page.locator('div[role="feed"] > div').all()) < max_results and scroll_attempts < 10:
            page.evaluate(f"document.querySelector('{sidebar_selector}').scrollTop += 1000;")
            time.sleep(2)
            current_height = page.evaluate(f"document.querySelector('{sidebar_selector}').scrollTop")
            if current_height == previous_height:
                scroll_attempts += 1
            else:
                scroll_attempts = 0
            previous_height = current_height

        # Extract cards
        cards = page.locator('div[role="feed"] > div').all()

        for card in cards:
            try:
                # Find link element inside the card
                link_el = card.locator('a[href*="/maps/place/"]').first
                if not link_el.count():
                    continue

                maps_link = link_el.get_attribute('href') or "no"
                name = link_el.get_attribute('aria-label') or "no"

                # Extract card text to find phone and website links
                card_text = card.inner_text()
                lines = [line.strip() for line in card_text.split('\n') if line.strip()]

                # Website URL detection from card buttons/links
                website = "no"
                website_el = card.locator('a[aria-label*="website"], a[data-value="Website"]').first
                if website_el.count():
                    website = website_el.get_attribute('href') or "no"

                # Phone detection via regex on text block
                phone_match = re.search(r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', card_text)
                phone = phone_match.group(0) if phone_match else "no"

                # Extract basic address/location line
                location = "Hopewell, VA"
                for line in lines:
                    if any(term in line for term in ["St", "Ave", "Rd", "Blvd", "Dr", "Lane", "VA"]):
                        location = line
                        break

                listings.append({
                    "name": name,
                    "phone": phone,
                    "location": location,
                    "maps_link": maps_link,
                    "website": website
                })

                if len(listings) >= max_results:
                    break

            except Exception:
                continue

        browser.close()

    return listings

def scrape_website_contact_info(website_url):
    """
    Visits a business website to extract email addresses.
    """
    if not website_url or website_url == "no":
        return "no", "no"
    
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        response = requests.get(website_url, headers=headers, timeout=5)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            text = soup.get_text()

            # Regex pattern for email extraction
            emails = set(re.findall(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', text))
            valid_emails = [e for e in emails if not e.endswith(('.png', '.jpg', '.jpeg', '.svg', '.gif', '.webp', '.css', '.js'))]
            email_str = ", ".join(valid_emails) if valid_emails else "no"

            return email_str, "no"
    except Exception:
        pass
    
>>>>>>> d625c934c629a600bb5c8bf5723542ef29881284
    return "no", "no"