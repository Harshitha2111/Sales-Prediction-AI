from agent import run_agent

print("Sales Prediction Assistant Started")
print("Enter values like this:")
print("temperature,fuel_price,cpi,unemployment\n")

while True:

    user_input=input("Enter values: ")

    if user_input.lower()=="exit":

        break

    response=run_agent(user_input)

    print("\nAgent Response:")
    print(response)
