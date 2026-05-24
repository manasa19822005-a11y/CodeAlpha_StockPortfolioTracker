stocks = {
    "APPLE": 100,
    "SAMSUNG": 200,
    "TESLA": 300
}

total = 0

stock_name = input("Enter company name: ").upper()
quantity = int(input("Enter quantity: "))

if stock_name in stocks:
    total = stocks[stock_name] * quantity
    print("Total Investment:", total)

else:
    print("Company not found")