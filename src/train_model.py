import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

def train():
    # 1. Load Data
    print("Loading data...")
    try:
        df = pd.read_csv('../data/geopolitical_data.csv')
    except FileNotFoundError:
        print("Error: CSV not found. Run generate_data.py first!")
        return

    # 2. Split into Features (X) and Target (y)
    X = df[['Stability_Index', 'Military_Spending', 'Protest_Count', 'Inflation_Rate']]
    y = df['Danger_Level']

    # 3. Split into Training and Testing sets (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Initialize and Train Model
    print("Training Random Forest Model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # 5. Evaluate
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"Model Accuracy: {accuracy * 100:.2f}%")
    print("\nClassification Report:\n", classification_report(y_test, predictions))

    # 6. Save the Model
    joblib.dump(model, '../models/geo_threat_model.pkl')
    print("Model saved to ../models/geo_threat_model.pkl")

if __name__ == "__main__":
    train()