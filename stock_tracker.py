
# Stock Portfolio Tracker

# Stock prices (sample prices)
stock_prices = {
    "TCS": 3500,
    "Infosys": 1500,
    "Wipro": 500,
    "HCL": 1800,
    "Reliance": 1200
}

total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

number = int(input("How many different stocks do you own? "))

for i in range(number):

    stock_name = input("Enter stock name: ").upper()

    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:

        price = stock_prices[stock_name]

        investment = price * quantity

        total_investment += investment

        print("Stock:", stock_name)
        print("Price:", price)
        print("Quantity:", quantity)
        print("Investment:", investment)

    else:
        print("Stock not available in our price list.")

print("\nTotal Investment: Rs.", total_investment)
print("Thank you for using Stock Portfolio Tracker!")
