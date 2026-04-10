from model import predict_sales

# run_agent now uses the local regression model directly to avoid LangChain/pydantic incompatibility on Python 3.14

def run_agent(query: str):
    """
    Input format:
    temperature,fuel_price,cpi,unemployment
    Example: 25,3.2,210,6
    """
    try:
        temp, fuel, cpi, unemployment = map(float, query.split(","))
        prediction = predict_sales(temp, fuel, cpi, unemployment)
        return f"Predicted Weekly Sales: {prediction:.2f}"
    except ValueError:
        return "Input error: provide 4 comma-separated numbers (temperature,fuel_price,cpi,unemployment)."
    except Exception as e:
        return f"Error: {e}"
