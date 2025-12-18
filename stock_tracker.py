stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}

total = 0
portfolio = {}

print("Stock Portfolio Tracker")
print("Available stocks:", stocks)

while True:
    name = input("Enter stock name (or done): ").upper()
    if name == "DONE":
        break
    if name in stocks:
        qty = int(input("Enter quantity: "))
        value = qty * stocks[name]
        portfolio[name] = value
        total += value
    else:
        print("Stock not found!")

print("\nYour Portfolio:")
for stock, value in portfolio.items():
    print(f"{stock}: ₹{value}")

print("Total Investment: ₹", total)

with open("portfolio.txt", "w") as f:
    f.write("Stock Portfolio\n")
    for stock, value in portfolio.items():
        f.write(f"{stock}: ₹{value}\n")
    f.write(f"Total Investment: ₹{total}")
