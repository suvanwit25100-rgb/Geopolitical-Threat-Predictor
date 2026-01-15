import joblib
import numpy as np

def predict_threat():
    # 1. Load the trained model
    try:
        model = joblib.load('../models/geo_threat_model.pkl')
    except FileNotFoundError:
        print("Model not found! Run train_model.py first.")
        return

    print("--- Geopolitical Threat Predictor ---")
    print("Enter the current statistics for the country:")

    try:
        # 2. Get User Input
        stability = float(input("Political Stability Index (0-10, where 10 is best): "))
        military = float(input("Military Spending (% of GDP): "))
        protests = int(input("Average Monthly Protest Count: "))
        inflation = float(input("Inflation Rate (%): "))

        # 3. Prepare data for the model
        features = np.array([[stability, military, protests, inflation]])
        
        # 4. Predict
        prediction = model.predict(features)[0]
        
        # 5. Output Result
        print("\n---------------------------------")
        print(f"PREDICTED THREAT LEVEL: {prediction.upper()}")
        print("---------------------------------")
        
        if prediction == "High":
            print("⚠️ ALERT: Immediate diplomatic intervention recommended.")
        elif prediction == "Medium":
            print("⚠️ WARNING: Monitor situation closely.")
        else:
            print("✅ STATUS: Situation appears stable.")

    except ValueError:
        print("Invalid input. Please enter numbers only.")

if __name__ == "__main__":
    predict_threat()