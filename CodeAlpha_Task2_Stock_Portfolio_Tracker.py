import csv
import os

STOCKS = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 170,
    "NVDA": 145
}

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def line():
    print("=" * 62)

def show_stocks():
    line()
    print(f'{"Stock":<12}{"Price ($)":>10}')
    line()
    for s, p in STOCKS.items():
        print(f"{s:<12}{p:>10}")
    line()

def portfolio():
    cart = {}

    while True:
        clear()
        print("STOCK PORTFOLIO TRACKER")
        line()
        show_stocks()

        stock = input("Enter stock symbol (or DONE): ").upper().strip()

        if stock == "DONE":
            break

        if stock not in STOCKS:
            input("Invalid stock. Press Enter...")
            continue

        try:
            qty = int(input(f"Quantity of {stock}: "))
            if qty <= 0:
                raise ValueError
        except ValueError:
            input("Invalid quantity. Press Enter...")
            continue

        cart[stock] = cart.get(stock, 0) + qty

    clear()
    print("YOUR PORTFOLIO")
    line()
    print(f'{"Stock":<10}{"Qty":>8}{"Price":>12}{"Value":>14}')
    line()

    total = 0
    rows = []

    for stock, qty in cart.items():
        value = STOCKS[stock] * qty
        total += value
        rows.append([stock, qty, STOCKS[stock], value])
        print(f"{stock:<10}{qty:>8}{STOCKS[stock]:>12}${value:>13}")

    line()
    print(f"{'TOTAL':<30}${total:>13}")
    line()

    if rows:
        save = input("\nSave report to CSV? (y/n): ").lower()
        if save == "y":
            with open("portfolio_report.csv", "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Stock", "Quantity", "Price", "Value"])
                writer.writerows(rows)
                writer.writerow([])
                writer.writerow(["Total", "", "", total])
            print("\nReport saved as portfolio_report.csv")

    input("\nPress Enter to exit...")

if __name__ == "__main__":
    portfolio()
