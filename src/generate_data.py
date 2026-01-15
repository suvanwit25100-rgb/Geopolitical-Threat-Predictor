import wbdata
import datetime

# Fetch real GDP and Inflation data for all countries
countries = "all"
indicators = {
    'NY.GDP.MKTP.KD.ZG': 'GDP Growth',
    'FP.CPI.TOTL.ZG': 'Inflation'
}
data_date = datetime.datetime(2023, 1, 1), datetime.datetime(2024, 1, 1)

# This pulls ACTUAL economic data from the internet
df = wbdata.get_dataframe(indicators, country=countries, data_date=data_date)
print(df.head())