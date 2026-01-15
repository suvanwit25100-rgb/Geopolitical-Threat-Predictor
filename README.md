# 🌍 Geopolitical Threat Predictor

A Machine Learning application that predicts the geopolitical "Danger Level" of a country by analyzing live economic data and stability indices.

## 🚀 Features
* **Hybrid AI:** Combines a Random Forest Classifier with live data streams.
* **Live API Integration:** Fetches real-time Inflation, Military Spending, and Stability data from the **World Bank API**.
* **Interactive Dashboard:** Built with Streamlit for real-time analysis.

## 🛠️ How to Run
1. Clone the repo: `git clone https://github.com/YOUR_USERNAME/Geopolitical-Threat-Predictor.git`
2. Install requirements: `pip install -r requirements.txt`
3. Generate the data: `python src/generate_data.py`
4. Train the model: `python src/train_model.py`
5. Run the dashboard: `streamlit run src/dashboard.py`

## 📊 Tech Stack
* Python 3.8+
* Scikit-Learn
* Pandas & NumPy
* Streamlit
* World Bank API (`wbdata`)
