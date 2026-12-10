<<<<<<< HEAD
import pandas as pd
from scrape import scrape_website_contact_info

def parse_business_data(raw_listings):
    """
    Cleans and structures raw listings into the requested spreadsheet output format.
    """
    structured_data = []

    for item in raw_listings:
        website = item.get("website", "no")
        if not website or website.strip() == "" or website == "N/A":
            website = "no"

        # Attempt website crawl for emails if a website exists
        email = "no"
        if website != "no":
            extracted_email, _ = scrape_website_contact_info(website)
            email = extracted_email if extracted_email != "Not Found" else "no"

        phone = item.get("phone", "no")
        if not phone or phone == "N/A":
            phone = "no"

        business_record = {
            "Business Name": item.get("name", "no"),
            "Contact Number": phone,
            "Emails": email,
            "Location": item.get("location", "no"),
            "Google Maps Link": item.get("maps_link", "no"),
            "Website": website
        }
        structured_data.append(business_record)

=======
import pandas as pd
from scrape import scrape_website_contact_info

def parse_business_data(raw_listings):
    """
    Cleans and structures raw listings into the requested spreadsheet output format.
    """
    structured_data = []

    for item in raw_listings:
        website = item.get("website", "no")
        if not website or website.strip() == "" or website == "N/A":
            website = "no"

        # Attempt website crawl for emails if a website exists
        email = "no"
        if website != "no":
            extracted_email, _ = scrape_website_contact_info(website)
            email = extracted_email if extracted_email != "Not Found" else "no"

        phone = item.get("phone", "no")
        if not phone or phone == "N/A":
            phone = "no"

        business_record = {
            "Business Name": item.get("name", "no"),
            "Contact Number": phone,
            "Emails": email,
            "Location": item.get("location", "no"),
            "Google Maps Link": item.get("maps_link", "no"),
            "Website": website
        }
        structured_data.append(business_record)

>>>>>>> d625c934c629a600bb5c8bf5723542ef29881284
    return pd.DataFrame(structured_data)