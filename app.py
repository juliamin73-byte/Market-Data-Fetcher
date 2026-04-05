import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt

st.title("Market Data Fetcher")
st.write("Enter stock tickers to see their 1-year performance summary and returns chart.")

user_input = st.text_input("Enter ticker symbols separated by commas (e.g. AAPL, MSFT, TSLA)")

if user_input:
    tickers = [t.strip().upper() for t in user_input.split(",")]
    results = []

    for ticker in tickers:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1y")

        current_price = hist["Close"].iloc[-1]
        year_high = hist["High"].max()
        year_low = hist["Low"].min()
        avg_volume = hist["Volume"].mean()
        start_price = hist["Close"].iloc[0]
        ytd_return = ((current_price - start_price) / start_price) * 100

        st.subheader(f"{ticker} Summary")
        col1, col2, col3 = st.columns(3)
        col1.metric("Current Price", f"${current_price:.2f}")
        col2.metric("52-Week High", f"${year_high:.2f}")
        col3.metric("52-Week Low", f"${year_low:.2f}")
        col1.metric("Avg Daily Volume", f"{avg_volume:,.0f}")
        col2.metric("1-Year Return", f"{ytd_return:.1f}%")

        results.append((ticker, ytd_return))

    fig, ax = plt.subplots(figsize=(10, 5))
    ticker_names = [r[0] for r in results]
    returns = [r[1] for r in results]
    colors = ["green" if r >= 0 else "red" for r in returns]
    ax.bar(ticker_names, returns, color=colors)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_title("1-Year Return by Stock (%)")
    ax.set_ylabel("Return (%)")
    st.pyplot(fig)