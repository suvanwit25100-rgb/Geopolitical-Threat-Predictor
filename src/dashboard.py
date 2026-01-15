import streamlit as st
import wbdata
import datetime
import joblib
import numpy as np
import pandas as pd

# --- PAGE SETUP ---
st.set_page_config(page_title="Geo-Threat AI", page_icon="🌍")

st.title("🌍 Geopolitical Threat Predictor")
st.markdown("This AI connects to the **World Bank** to analyze live economic and political stability data, then predicts the danger level of a country.")

# --- 1. LOAD THE BRAIN (MODEL) ---
try:
    model = joblib.load('../models/geo_threat_model.pkl')
except:
    st.error("❌ Model not found! Please run 'train_model.py' first.")
    st.stop()

# --- 2. SIDEBAR INPUTS ---
st.sidebar.header("User Input")
country_code = st.sidebar.text_input("Enter Country Code (e.g., IND, USA):", "IND").upper()
protests = st.sidebar.slider("Estimated Monthly Protests:", 0, 2000, 50)

# --- 3. FETCH LIVE DATA FUNCTION ---
def get_live_data(code):
    indicators = {
        'FP.CPI.TOTL.ZG': 'Inflation',
        'MS.MIL.XPND.GD.ZS': 'Military Spending',
        'PV.EST': 'Stability Index'
    }
    # Date range (Last 5 years)
    data_date = (datetime.datetime(2020, 1, 1), datetime.datetime(2025, 1, 1))
    
    try:
        df = wbdata.get_dataframe(indicators, country=code, date=data_date)
        
        # Get latest non-empty values
        # We use a helper function to safely get the first valid number
        def get_latest(column_name):
            clean_series = df[column_name].dropna()
            if clean_series.empty:
                return 0.0
            return clean_series.iloc[0]

        inflation = get_latest('Inflation')
        military = get_latest('Military Spending')
        raw_stability = get_latest('Stability Index')
        
        # Convert Stability to 0-10 scale
        stability_score = round((raw_stability + 2.5) * 2, 2)
        
        return stability_score, military, inflation
        
    except Exception as e:
        return None, None, None

# --- 4. MAIN APP LOGIC ---
if st.sidebar.button("Analyze Country"):
    with st.spinner(f"Connecting to World Bank satellite data for {country_code}..."):
        stability, military, inflation = get_live_data(country_code)

    if stability is not None:
        # SHOW DATA
        col1, col2, col3 = st.columns(3)
        col1.metric("Stability Score (0-10)", f"{stability}")
        col2.metric("Inflation Rate", f"{inflation:.2f}%")
        col3.metric("Military Spending", f"{military:.2f}%")

        # MAKE PREDICTION
        features = np.array([[stability, military, protests, inflation]])
        prediction = model.predict(features)[0]

        st.divider()
        st.subheader("AI Prediction Analysis")

        if prediction == "High":
            st.error(f"🔴 DANGER LEVEL: {prediction}")
            st.write("⚠️ **Recommendation:** Immediate diplomatic intervention or evacuation.")
        elif prediction == "Medium":
            st.warning(f"🟠 DANGER LEVEL: {prediction}")
            st.write("⚠️ **Recommendation:** Exercise high caution. Monitor local news.")
        else:
            st.success(f"🟢 DANGER LEVEL: {prediction}")
            st.write("✅ **Recommendation:** Region appears stable.")
            
    else:
        st.error(f"Could not find data for {country_code}. Check the code and try again.")