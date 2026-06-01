# Smart Dealership AI 🏎️

A full-stack, dual-currency machine learning application that predicts vehicle prices based on brand, manufacturing year, and dynamic odometer readings.

## 🌟 Features
* **Machine Learning Engine:** Utilizes a Scikit-Learn `LinearRegression` model trained on historical market data.
* **Continuous Prediction:** Generalizes data to provide accurate pricing for exact, random mileage inputs rather than relying on static database lookups.
* **Dual Currency Conversion:** Dynamically calculates and formats output in both USD ($) and INR (₹).
* **Modern UI/UX:** Built with a premium Glassmorphism design and responsive inputs.

## 🛠️ Tech Stack
* **Frontend:** HTML5, CSS3 (Glassmorphism), Vanilla JavaScript
* **Backend API:** Python, Flask, Flask-CORS
* **Data Science:** Pandas, Scikit-Learn (Pipelines, One-Hot Encoding)

## 🚀 How to Run Locally
1. Clone the repository.
2. Open the terminal and install dependencies: `pip install flask flask-cors pandas scikit-learn`
3. Navigate to the backend folder and run the server: `python server.py`
4. Open `frontend/index.html` in any web browser.

---
*Built by [Sanjay RN]*
