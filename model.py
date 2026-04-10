import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("dataset.csv")
X = data[["Temperature","Fuel_Price","CPI","Unemployment"]]
y = data["Weekly_Sales"]
model = LinearRegression().fit(X, y)

def predict_sales(temp, fuel, cpi, unemployment):
    input_data = pd.DataFrame(
        [[temp, fuel, cpi, unemployment]],
        columns=["Temperature", "Fuel_Price", "CPI", "Unemployment"],
    )
    prediction = model.predict(input_data)
    return float(prediction[0])
