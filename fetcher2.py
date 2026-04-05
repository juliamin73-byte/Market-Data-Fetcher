import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

def fetch_stock_data(ticker):
    stock = yf.Ticker(ticker)
    hist = stock.history(period="1y")
    return stock, hist

def summarize(ticker, stock, hist):
    current_price = hist["Close"].iloc[-1]
    year_high = hist["High"].max()
    year_low = hist["Low"].min()
    avg_volume = hist["Volume"].mean()

    start_price = hist["Close"].iloc[0]
    ytd_return = ((current_price - start_price) / start_price) * 100

    print(f"\n--- {ticker.upper()} Summary ---")
    print(f"Current price:   ${current_price:.2f}")
    print(f"52-week high:    ${year_high:.2f}")
    print(f"52-week low:     ${year_low:.2f}")
    print(f"Avg daily vol:   {avg_volume:,.0f} shares")
    print(f"1-year return:   {ytd_return:.1f}%")

    return ytd_return

def save_to_csv(ticker, hist):
    filename = f"{ticker.upper()}_data.csv"
    hist.to_csv(filename)
    print(f"Data saved to {filename}")

def plot_returns(results):
    tickers = [r[0] for r in results]
    returns = [r[1] for r in results]
    colors = ["green" if r >= 0 else "red" for r in returns]

    plt.figure(figsize=(10, 6))
    plt.bar(tickers, returns, color=colors)
    plt.axhline(0, color="black", linewidth=0.8)
    plt.title("1-Year Return by Stock (%)")
    plt.ylabel("Return (%)")
    plt.savefig("returns_chart.png")
    plt.show()
    print("Chart saved as returns_chart.png")

if __name__ == "__main__":
    user_input = input("Enter ticker symbols separated by commas (e.g. AAPL, MSFT, TSLA): ")
    tickers = [t.strip().upper() for t in user_input.split(",")]
    results = []

    for ticker in tickers:
        stock, hist = fetch_stock_data(ticker)
        ytd = summarize(ticker, stock, hist)
        save_to_csv(ticker, hist)
        results.append((ticker, ytd))

    plot_returns(results)