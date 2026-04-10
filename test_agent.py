import pandas as pd
from agent import run_agent
from model import predict_sales


def test_agent_output_format():
    out = run_agent("25,3.5,220,7")
    assert out.startswith("Predicted Weekly Sales:")


def test_model_prediction_consistency():
    data = pd.read_csv("dataset.csv")
    sample = data.iloc[0]
    expected = float(sample["Weekly_Sales"])
    predicted = predict_sales(
        float(sample["Temperature"]),
        float(sample["Fuel_Price"]),
        float(sample["CPI"]),
        float(sample["Unemployment"]),
    )
    # Test basic consistency; adjust tolerance based on dataset scale
    assert abs(predicted - expected) < expected * 0.5
