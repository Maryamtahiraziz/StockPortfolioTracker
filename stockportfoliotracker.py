"""
Simple Stock Tracker
---------------------
- User inputs stock names and quantities
- Prices are looked up from a hardcoded dictionary
- Total investment is calculated and displayed
- Results are saved to a .csv file
"""

import csv
from datetime import datetime

# Hardcoded stock prices (in USD)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145,
    "META": 300,
    "NFLX": 480
}


def get_user_stocks():
    """Ask the user for stock names and quantities until they type 'done'."""
    portfolio = {}

    print("Available stocks and prices:")
    for stock, price in stock_prices.items():
        print(f"  {stock}: ${price}")

    print("\nEnter stock symbol and quantity (type 'done' to finish)")

    while True:
        stock = input("\nStock symbol (or 'done'): ").strip().upper()

        if stock == "DONE":
            break

        if stock not in stock_prices:
            print(f"'{stock}' not found in price list. Try again.")
            continue

        try:
            quantity = int(input(f"Quantity of {stock}: ").strip())
            if quantity <= 0:
                print("Quantity must be a positive number.")
                continue
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        # If stock already entered, add to existing quantity
        portfolio[stock] = portfolio.get(stock, 0) + quantity

    return portfolio


def calculate_investment(portfolio):
    """Calculate value per stock and total investment."""
    details = []
    total = 0

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        total += value
        details.append({
            "stock": stock,
            "price": price,
            "quantity": quantity,
            "value": value
        })

    return details, total


def display_results(details, total):
    """Print a summary table to the console."""
    print("\n" + "=" * 45)
    print(f"{'Stock':<8}{'Price':<10}{'Qty':<8}{'Value':<10}")
    print("-" * 45)

    for row in details:
        print(f"{row['stock']:<8}${row['price']:<9}{row['quantity']:<8}${row['value']:<10}")

    print("=" * 45)
    print(f"TOTAL INVESTMENT: ${total}")
    print("=" * 45)


def save_to_csv(details, total, filename="investment_report.csv"):
    """Save the results to a CSV file."""
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Price (USD)", "Quantity", "Value (USD)"])

        for row in details:
            writer.writerow([row["stock"], row["price"], row["quantity"], row["value"]])

        writer.writerow([])
        writer.writerow(["Total Investment", "", "", total])
        writer.writerow(["Generated on", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])

    print(f"\nReport saved to '{filename}'")


def main():
    print("=== Simple Stock Investment Tracker ===\n")

    portfolio = get_user_stocks()

    if not portfolio:
        print("\nNo stocks entered. Exiting.")
        return

    details, total = calculate_investment(portfolio)
    display_results(details, total)

    save_choice = input("\nSave report to CSV file? (y/n): ").strip().lower()
    if save_choice == "y":
        save_to_csv(details, total)

    print("\nThank you for using the Stock Tracker!")


if __name__ == "__main__":
    main()