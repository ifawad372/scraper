<<<<<<< HEAD
import streamlit as st
import pandas as pd
from scrape import scrape_google_maps
from parse import parse_business_data

st.set_page_config(page_title="B2B Lead Generation Scraper", layout="wide")

st.title("🎯 Local Business Lead Generator for Outreach")
st.write("Input a Google Maps search link for a target US county/area to extract leads into a clean spreadsheet.")

# Input Field
maps_url = st.text_input(
    "Paste Google Maps Search URL (e.g., Plumbers in Cook County IL):")
max_results = st.slider("Max businesses to scrape:",
                        min_value=10, max_value=100, value=30)

if st.button("Start Scraping Leads"):
    if not maps_url:
        st.warning("Please enter a valid Google Maps URL.")
    else:
        with st.spinner("Scraping Google Maps and analyzing business websites..."):
            # 1. Scrape raw data
            raw_data = scrape_google_maps(maps_url, max_results=max_results)

            if not raw_data:
                st.error(
                    "No data found or URL structure blocked. Try a different search link.")
            else:
                # 2. Parse and structure data
                df = parse_business_data(raw_data)

                st.success(f"Successfully scraped {len(df)} businesses!")
                st.dataframe(df)

                # 3. Export to CSV / Spreadsheet
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="📥 Download Leads Spreadsheet (CSV)",
                    data=csv,
                    file_name="county_business_leads.csv",
                    mime="text/csv",
                )
=======
import streamlit as st
import pandas as pd
from scrape import scrape_google_maps
from parse import parse_business_data

st.set_page_config(page_title="B2B Lead Generation Scraper", layout="wide")

st.title("🎯 Local Business Lead Generator for Outreach")
st.write("Input a Google Maps search link for a target US county/area to extract leads into a clean spreadsheet.")

# Input Field
maps_url = st.text_input(
    "Paste Google Maps Search URL (e.g., Plumbers in Cook County IL):")
max_results = st.slider("Max businesses to scrape:",
                        min_value=10, max_value=100, value=30)

if st.button("Start Scraping Leads"):
    if not maps_url:
        st.warning("Please enter a valid Google Maps URL.")
    else:
        with st.spinner("Scraping Google Maps and analyzing business websites..."):
            # 1. Scrape raw data
            raw_data = scrape_google_maps(maps_url, max_results=max_results)

            if not raw_data:
                st.error(
                    "No data found or URL structure blocked. Try a different search link.")
            else:
                # 2. Parse and structure data
                df = parse_business_data(raw_data)

                st.success(f"Successfully scraped {len(df)} businesses!")
                st.dataframe(df)

                # 3. Export to CSV / Spreadsheet
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="📥 Download Leads Spreadsheet (CSV)",
                    data=csv,
                    file_name="county_business_leads.csv",
                    mime="text/csv",
                )
>>>>>>> d625c934c629a600bb5c8bf5723542ef29881284
