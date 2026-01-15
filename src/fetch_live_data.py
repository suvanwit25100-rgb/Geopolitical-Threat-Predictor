import wbdata
import datetime
import pycountry

def get_country_stats(country_code):
    print(f"\n--- Fetching live data for {country_code} ---")
    
    indicators = {
        'FP.CPI.TOTL.ZG': 'Inflation_Rate',
        'MS.MIL.XPND.GD.ZS': 'Military_Spending',
        'PV.EST': 'Stability_Index'
    }

    # Set the date range
    data_date = (datetime.datetime(2020, 1, 1), datetime.datetime(2024, 1, 1))

    try:
        # --- THE FIX IS ON THIS LINE BELOW (changed 'data_date' to 'date') ---
        df = wbdata.get_dataframe(indicators, country=country_code, date=data_date)
        
        # Clean the data
        latest_inflation = df['Inflation_Rate'].dropna().iloc[0] if not df['Inflation_Rate'].dropna().empty else 0
        latest_military = df['Military_Spending'].dropna().iloc[0] if not df['Military_Spending'].dropna().empty else 0
        latest_stability = df['Stability_Index'].dropna().iloc[0] if not df['Stability_Index'].dropna().empty else 0

        # Convert Stability to 0-10 scale
        converted_stability = round((latest_stability + 2.5) * 2, 2)

        print(f"✅ Data Found!")
        print(f"   • Inflation Rate: {latest_inflation:.2f}%")
        print(f"   • Military Spending: {latest_military:.2f}% of GDP")
        print(f"   • Stability Index (Converted): {converted_stability}/10")
        
        return converted_stability, latest_military, latest_inflation

    except Exception as e:
        print(f"❌ Error fetching data: {e}")
        return None, None, None

if __name__ == "__main__":
    code = input("Enter 3-letter Country Code (e.g., IND, USA, SYR): ").upper()
    get_country_stats(code)