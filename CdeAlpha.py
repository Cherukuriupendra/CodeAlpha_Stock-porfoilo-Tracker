# Stock Portfolio Tracker
# First, let's define the current stock prices using a dictionary. You can modify these prices as needed.

stock_prices = {
    "AAPL": 180.00,
    "GOOG": 150.00,
    "TSLA": 250.00,
    "AMZN": 135.00,
    "MSFT": 300.00
}

print("Defined stock prices:")
for stock, price in stock_prices.items():
    print(f"  {stock}: ${price:.2f}")


# Now, let's get your portfolio details. You will be asked to enter the stock symbol and quantity. Enter 'done' when you are finished adding stocks.


portfolio = {}


while True:
    stock_symbol = input("Enter stock symbol (AAPL, GOOG, TSLA, AMZN, MSFT) or 'done' to finish: ").upper()
    if stock_symbol == 'DONE':
        break
    if stock_symbol not in stock_prices:
        print(f"Warning: '{stock_symbol}' not found in defined stock prices. Please try again or add it to the `stock_prices` dictionary.")
        continue
    
    while True:
        try:
            quantity = int(input(f"Enter quantity for {stock_symbol}: "))
            if quantity <= 0:
                print("Quantity must be a positive number.")
            else:
                portfolio[stock_symbol] = quantity
                break
        except ValueError:
            print("Invalid quantity. Please enter a whole number.")

print("\nYour current portfolio:")
for stock, quantity in portfolio.items():
    print(f"  {stock}: {quantity} shares")



# With your portfolio defined, let's calculate the total investment value.


total_investment = 0.0
stock_investments = {}

print("\nCalculating total investment...")
for stock, quantity in portfolio.items():
    if stock in stock_prices:
        current_price = stock_prices[stock]
        investment_value = current_price * quantity
        stock_investments[stock] = investment_value
        total_investment += investment_value
        print(f"  {stock}: {quantity} shares * ${current_price:.2f}/share = ${investment_value:.2f}")
    else:
        print(f"  Error: Price for {stock} not found. Skipping.")

print(f"\nTotal Portfolio Investment Value: ${total_investment:.2f}")

# Finally, you can save your portfolio and total investment value to a text file.


output_filename = "stock_portfolio.txt"

with open(output_filename, 'w') as f:
    f.write("Stock Portfolio Summary\n")
    f.write("-------------------------\n")
    for stock, quantity in portfolio.items():
        f.write(f"Stock: {stock}, Quantity: {quantity}\n")
    f.write("\nDetailed Investments:\n")
    for stock, value in stock_investments.items():
        f.write(f"  {stock}: ${value:.2f}\n")
    f.write(f"\nTotal Investment Value: ${total_investment:.2f}\n")

print(f"Portfolio summary saved to '{output_filename}'")