# Simple Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330
}

total_value = 0

print(" Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print(" Stock not available")
        continue

    quantity = int(input(f"Enter quantity of {stock}: "))
    value = stock_prices[stock] * quantity
    total_value += value

    print(f"Added {stock}: ₹{value}")

print("\n& Total Portfolio Value: ₹", total_value)
print(" Portfolio calculation completed")
