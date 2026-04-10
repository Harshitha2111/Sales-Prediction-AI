from model import predict_sales

def sales_prediction_tool(input_text: str):
    """
    Input format:
    temperature,fuel_price,cpi,unemployment
    Example:
    25,3.2,210,6
    """
    try:
        temp, fuel, cpi, unemployment = map(float, input_text.split(","))
        prediction = predict_sales(temp, fuel, cpi, unemployment)
        return f"Predicted Weekly Sales: {prediction:.2f}"
    except Exception as e:
        return f"Error: {str(e)}"
