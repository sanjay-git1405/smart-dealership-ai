import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import pickle

# 1. Expanded Dataset with Indian Market Brands
data = {
    'make': [
        'Toyota', 'Honda', 'Ford', 'BMW', 'Toyota', 'Honda', 'Ford', 'BMW',
        'Maruti Suzuki', 'Hyundai', 'Tata', 'Mahindra', 'Maruti Suzuki', 'Hyundai', 'Tata', 'Mahindra'
    ],
    'year': [
        2022, 2021, 2020, 2023, 2015, 2018, 2019, 2016,
        2023, 2022, 2024, 2021, 2018, 2017, 2020, 2019
    ],
    'mileage': [
        15000, 25000, 40000, 10000, 100000, 60000, 50000, 80000,
        12000, 22000, 5000, 35000, 75000, 85000, 45000, 55000
    ],
    'price': [
        22000, 20000, 18000, 45000, 12000, 15000, 16000, 25000,
        9000, 11000, 14000, 16000, 5000, 5500, 8500, 10500
    ]
}
df = pd.DataFrame(data)

X = df[['make', 'year', 'mileage']]
y = df['price']

# 2. Create the Preprocessor
preprocessor = ColumnTransformer(
    transformers=[('cat', OneHotEncoder(handle_unknown='ignore'), ['make'])],
    remainder='passthrough'
)

# 3. Create the Pipeline
model = Pipeline(steps=[('preprocessor', preprocessor),
                        ('regressor', LinearRegression())])

# 4. Train and Save
model.fit(X, y)
with open('price_model.pkl', 'wb') as file:
    pickle.dump(model, file)
print("Upgraded AI Model with Indian Brands saved successfully!")