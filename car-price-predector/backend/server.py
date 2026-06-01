from flask import Flask, jsonify, request
from flask_cors import CORS
import pickle
import pandas as pd

print("--- SERVER IS STARTING UP ---")

app = Flask(__name__)
CORS(app)

# 1. Load the trained machine learning model into memory
with open('price_model.pkl', 'rb') as file:
    model = pickle.load(file)
    print("AI Model Loaded Successfully!")

@app.route('/predict', methods=['POST'])
def predict_price():
    try:
        # 2. Catch the data thrown by your JavaScript frontend
        data = request.get_json()
        make = data['make']
        year = int(data['year'])
        mileage = int(data['mileage'])

        # 3. Format it exactly how the new ML Pipeline expects it
        input_data = pd.DataFrame({'make': [make], 'year': [year], 'mileage': [mileage]})
        
        # 4. Make the real prediction!
        prediction = model.predict(input_data)
        predicted_price_usd = int(prediction[0])
        
        # 5. Currency Conversion (1 USD = 83 INR)
        predicted_price_inr = predicted_price_usd * 83

        # 6. Send both currencies back to the website
        return jsonify({
            "status": "success", 
            "price_usd": predicted_price_usd,
            "price_inr": predicted_price_inr
        })
    
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=8000)