import wbdata
import datetime
import joblib
import numpy as np
import pycountry

def get_live_data(country_code):
    print(f"\nCONNECTING TO WORLD BANK: Fetching data for {country_code}...")
    
    indicators = {
        'FP.CPI.TOTL.ZG': 'Inflation_Rate',
        'MS.MIL.XPND.GD.ZS': 'Military_Spending',
        'PV.EST': 'Stability_Index'
    }
    
    data_date = (datetime.datetime(2020, 1, 1), datetime.datetime(2025, 1, 1))

    try:
        df = wbdata.get_dataframe(indicators, country=country_code, date=data_date)
        
        latest_inflation = df['Inflation_Rate'].dropna().iloc[0] if not df['Inflation_Rate'].dropna().empty else 0
        latest_military = df['Military_Spending'].dropna().iloc[0] if not df['Military_Spending'].dropna().empty else 0
        raw_stability = df['Stability_Index'].dropna().iloc[0] if not df['Stability_Index'].dropna().empty else 0

        stability_score = round((raw_stability + 2.5) * 2, 2)
        
        print(f"✅ DATA FOUND:")
        print(f"   - Stability Index: {stability_score}/10")
        print(f"   - Military Spending: {latest_military:.2f}%")
        print(f"   - Inflation Rate: {latest_inflation:.2f}%")
        
        return stability_score, latest_military, latest_inflation

    except Exception as e:
        print(f"❌ Error: Could not find data for {country_code}. Check your internet or code.")
        return None, None, None

# --- PART 2: THE PREDICTOR (The Brain) ---
def make_prediction():
    # 1. Load the trained model
    try:
        model = joblib.load('../models/geo_threat_model.pkl')
    except FileNotFoundError:
        print("Error: Model not found! Run 'train_model.py' first.")
        return

    # 2. Get Country Code
    code = input("\nENTER 3-LETTER COUNTRY CODE (e.g., IND, USA, SYR): ").upper()
    
    # 3. Fetch Automated Data
    stability, military, inflation = get_live_data(code)
    
    if stability is None: 
        return # Stop if fetch failed

    # 4. Get Manual Input (Protests)
    try:
        print("\n⚠️ HUMAN INPUT REQUIRED:")
        protests = int(input(f"   Enter estimated monthly protest count for {code}: "))
    except ValueError:
        print("Invalid number. Using 0.")
        protests = 0

    # 5. Predict
    features = np.array([[stability, military, protests, inflation]])
    prediction = model.predict(features)[0]
    
    # 6. Final Report
    print("\n" + "="*40)
    print(f"   FINAL REPORT FOR {code}")
    print("="*40)
    
    if prediction == "High":
        print(f"🔴 DANGER LEVEL: {prediction.upper()}")
        print("   Action: Immediate diplomatic intervention recommended.")
    elif prediction == "Medium":
        print(f"🟠 DANGER LEVEL: {prediction.upper()}")
        print("   Action: Monitor situation closely.")
    else:
        print(f"🟢 DANGER LEVEL: {prediction.upper()}")
        print("   Action: Region appears stable.")
    print("="*40 + "\n")

if __name__ == "__main__":
    make_prediction()