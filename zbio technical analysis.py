import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Fetch 1-year daily data for ZBIO and XBI (Biotech Benchmark)
tickers = ["ZBIO", "XBI"]
data = yf.download(tickers, period="1y", interval="1d", auto_adjust=True)

df = pd.DataFrame({
    "Close": data["Close"]["ZBIO"],
    "High": data["High"]["ZBIO"],
    "Low": data["Low"]["ZBIO"],
    "Volume": data["Volume"]["ZBIO"],
    "XBI_Close": data["Close"]["XBI"]
}).dropna()

# 2. Calculate Moving Averages & 14-Day RSI
df["SMA_50"] = df["Close"].rolling(window=50).mean()
df["SMA_200"] = df["Close"].rolling(window=200).mean()

delta = df["Close"].diff()
gain = delta.clip(lower=0).rolling(window=14).mean()
loss = (-delta.clip(upper=0)).rolling(window=14).mean()
rs = gain / loss
df["RSI_14"] = 100 - (100 / (1 + rs))

# 3. Calculate 14-Day ATR (Volatility-Adjusted Stop-Loss Sizing)
high_low = df["High"] - df["Low"]
high_close = (df["High"] - df["Close"].shift()).abs()
low_close = (df["Low"] - df["Close"].shift()).abs()
tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
df["ATR_14"] = tr.rolling(window=14).mean()

# 4. Calculate Daily Returns & Beta vs. XBI
df["ZBIO_Ret"] = df["Close"].pct_change()
df["XBI_Ret"] = df["XBI_Close"].pct_change()
beta_xbi = df["ZBIO_Ret"].cov(df["XBI_Ret"]) / df["XBI_Ret"].var()

latest_price = df["Close"].iloc[-1]
latest_atr = df["ATR_14"].iloc[-1]
suggested_stop = latest_price - (2.5 * latest_atr)

print(f"Latest ZBIO Price: ${latest_price:.2f}")
print(f"14-Day RSI: {df['RSI_14'].iloc[-1]:.1f}")
print(f"14-Day ATR: ${latest_atr:.2f} | Suggested 2.5x ATR Stop-Loss: ${suggested_stop:.2f}")
print(f"1-Year Beta vs. XBI Biotech ETF: {beta_xbi:.2f}")

# 5. Plot Price, Moving Averages, Support/Resistance & RSI
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), gridspec_kw={"height_ratios": [3, 1]}, sharex=True)

ax1.plot(df.index, df["Close"], label="ZBIO Close", color="#1f77b4", linewidth=2)
ax1.plot(df.index, df["SMA_50"], label="50-Day SMA", color="#ff7f0e", linestyle="--")
ax1.plot(df.index, df["SMA_200"], label="200-Day SMA", color="#2ca02c", linestyle="-.")

# Key Technical Levels
ax1.axhspan(24.00, 25.50, color="green", alpha=0.12, label="Support / Entry Zone ($24.00-$25.50)")
ax1.axhline(28.75, color="red", linestyle=":", linewidth=1.3, label="Resistance ($28.75)")
ax1.axhline(21.50, color="black", linestyle="--", linewidth=1.1, label="Hard Stop-Loss ($21.50)")

ax1.set_title("Zenas BioPharma (NASDAQ: ZBIO) — Technical Setup & Trade Execution", fontsize=14, fontweight="bold")
ax1.set_ylabel("Price (USD)")
ax1.legend(loc="upper left")
ax1.grid(True, alpha=0.3)

# RSI Subplot
ax2.plot(df.index, df["RSI_14"], color="purple", label="14-Day RSI")
ax2.axhline(70, color="red", linestyle="--", alpha=0.6)
ax2.axhline(30, color="green", linestyle="--", alpha=0.6)
ax2.set_ylabel("RSI (14)")
ax2.set_ylim(0, 100)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("ZBIO_Technical_Chart.png", dpi=300)
plt.show()
