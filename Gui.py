# streamlit_app.py
import streamlit as st
import pandas as pd
from io import BytesIO
from scraper import scrape_google_maps

st.set_page_config(page_title=" GMaps Data Scraper", layout="wide")
st.title("Google Maps DataScraper")

with st.sidebar:
    st.header("Search settings")
    niche = st.text_input("Niche (e.g. 'hospital,Resturants')", value="")
    city = st.text_input("City (e.g. 'Islamabad, Pakistan')", value="Islamabad, Pakistan")
    max_results = st.number_input("Max results", min_value=1, max_value=1000, value=10, step=1)
    fetch_email = st.checkbox("Visit business website and attempt to extract email", value=True)
    run = st.button("Run search")

def df_to_excel_bytes(df: pd.DataFrame) -> bytes:
    buffer = BytesIO()
    # use pandas' ExcelWriter with openpyxl (default)
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="results")
    buffer.seek(0)
    return buffer.getvalue()

if run:
    st.info(f"Running search: {niche} in {city} (limit={max_results})")
    try:
        df = scrape_google_maps(niche, city, limit=int(max_results), fetch_email=fetch_email)
    except Exception as e:
        st.error(f"Search failed: {e}")
        raise

    st.success(f"Found {len(df)} results")
    st.dataframe(df)

    csv_bytes = df.to_csv(index=False).encode("utf-8-sig")
    st.download_button("Download CSV", data=csv_bytes, file_name=f"{niche}_{city}.csv", mime="text/csv")

    try:
        xlsx_bytes = df_to_excel_bytes(df)
        st.download_button(
            "Download Excel",
            data=xlsx_bytes,
            file_name=f"{niche}_{city}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    except Exception as e:
        st.warning("Could not produce XLSX: " + str(e))
