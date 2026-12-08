import argparse
import sys
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def fetch_clean_data(ticker: str, benchmark: str, period: str) -> pd.DataFrame:
    """Download and align adjusted OHLC data for any ticker and benchmark."""
    raw = yf.download(
        [ticker, benchmark],
        period=period,
        interval="1d",
        auto_adjust=True,
        progress=False,
    )
    if raw.empty or "Close" not in raw:
        raise ValueError(f"No market data returned for '{ticker}' or '{benchmark}'.")

    # Handle single vs. multi-ticker column structures safely
    try:
        df = pd.DataFrame({
            "Close": raw["Close"][ticker],
            "High": raw["High"][ticker],
            "Low": raw["Low"][ticker],
            "Bench_Close": raw["Close"][benchmark],
        }).dropna()
    except KeyError as exc:
        raise ValueError(f"Invalid ticker symbol provided: {exc}") from exc

    if len(df) < 65:
        raise ValueError(
            f"Insufficient overlapping history ({len(df)} days). Need at least 65 trading days."
        )

    return df


def analyze_equity_risk(
    ticker: str,
    benchmark: str,
    period: str = "2y",
    sim_days: int = 30,
    n_sims: int = 5000,
    seed: int = 42,
) -> None:
    df = fetch_clean_data(ticker, benchmark, period)

    # 1. Log Returns & Annualized Volatility (252 trading days)
    df["Log_Ret"] = np.log(df["Close"] / df["Close"].shift(1))
    df["Bench_Ret"] = np.log(df["Bench_Close"] / df["Bench_Close"].shift(1))
    returns = df["Log_Ret"].dropna()

    ann_vol = returns.std() * np.sqrt(252)

    # 2. Static & 60-Day Rolling Sector Beta
    static_beta = df["Log_Ret"].cov(df["Bench_Ret"]) / df["Bench_Ret"].var()
    rolling_cov = df["Log_Ret"].rolling(60).cov(df["Bench_Ret"])
    rolling_var = df["Bench_Ret"].rolling(60).var()
    df["Rolling_Beta_60d"] = rolling_cov / rolling_var

    # 3. Tail Risk: 95% Historical VaR vs. Parametric Normal VaR & Expected Shortfall (CVaR)
    var_95 = np.percentile(returns, 5)
    cvar_95 = returns[returns <= var_95].mean()
    norm_var_95 = returns.mean() - 1.645 * returns.std()

    # 4. 14-Day ATR for Volatility-Adjusted Sizing
    tr = pd.concat(
        [
            df["High"] - df["Low"],
            (df["High"] - df["Close"].shift()).abs(),
            (df["Low"] - df["Close"].shift()).abs(),
        ],
        axis=1,
    ).max(axis=1)
    df["ATR_14"] = tr.rolling(14).mean()

    latest_price = df["Close"].iloc[-1]
    latest_atr = df["ATR_14"].iloc[-1]
    atr_stop = latest_price - (2.5 * latest_atr)

    # 5. NumPy Bootstrapped Monte Carlo Simulation
    rng = np.random.default_rng(seed)
    sampled_returns = rng.choice(returns.values, size=(sim_days, n_sims), replace=True)
    price_paths = latest_price * np.exp(np.cumsum(sampled_returns, axis=0))
    price_paths = np.vstack([np.full(n_sims, latest_price), price_paths])
    p5, p50, p95 = np.percentile(price_paths, [5, 50, 95], axis=1)

    # Console Summary
    print(f"\n=== Quantitative Risk Report: {ticker} vs. {benchmark} ({period}) ===")
    print(f"Latest Price:           {latest_price:.2f}")
    print(f"Annualized Volatility:  {ann_vol:.1%}")
    print(f"Full-Period Beta:       {static_beta:.2f} (vs. {benchmark})")
    print(f"95% Historical VaR:     {var_95:.2%} (Parametric Normal VaR: {norm_var_95:.2%})")
    print(f"95% Expected Shortfall: {cvar_95:.2%} (Avg loss on worst 5% of days)")
    print(f"14-Day ATR:             {latest_atr:.2f} | 2.5x ATR Stop: {atr_stop:.2f}")
    print(f"{sim_days}-Day Sim 5th/95th:    {p5[-1]:.2f} / {p95[-1]:.2f}\n")

    # 6. Visualization: 3-Panel Dashboard
    fig, (ax1, ax2, ax3) = plt.subplots(
        3, 1, figsize=(12, 11), gridspec_kw={"height_ratios": [2, 1.2, 1.5]}
    )

    ax1.plot(df.index, df["Close"], label=f"{ticker} Close", color="#1f77b4", linewidth=1.8)
    ax1.plot(
        df.index,
        df["Close"] - 2.5 * df["ATR_14"],
        label="2.5x ATR Trailing Risk Band",
        color="#d62728",
        linestyle="--",
        alpha=0.8,
    )
    ax1.set_title(
        f"{ticker} Quantitative Risk Profile & Bootstrapped Monte Carlo ({n_sims:,} Paths)",
        fontsize=13,
        fontweight="bold",
    )
    ax1.set_ylabel("Price")
    ax1.legend(loc="upper left")
    ax1.grid(True, alpha=0.3)

    ax2.plot(
        df.index,
        df["Rolling_Beta_60d"],
        color="#2ca02c",
        label=f"60-Day Rolling Beta vs. {benchmark}",
    )
    ax2.axhline(static_beta, color="black", linestyle=":", label=f"Full-Period Beta ({static_beta:.2f})")
    ax2.axhline(1.0, color="gray", linestyle="--", alpha=0.5)
    ax2.set_ylabel("Beta")
    ax2.legend(loc="upper left")
    ax2.grid(True, alpha=0.3)

    days_axis = np.arange(sim_days + 1)
    ax3.plot(days_axis, price_paths[:, :50], color="#1f77b4", alpha=0.08)
    ax3.plot(days_axis, p50, color="#1f77b4", linewidth=2, label="Median Simulated Path (50th Pct)")
    ax3.fill_between(
        days_axis, p5, p95, color="#1f77b4", alpha=0.2, label="90% Confidence Cone (5th–95th Pct)"
    )
    ax3.axhline(atr_stop, color="#d62728", linestyle="--", label=f"Current 2.5x ATR Stop ({atr_stop:.2f})")
    ax3.set_title(f"{sim_days}-Day Bootstrapped Forward Price Distribution", fontsize=11, fontweight="bold")
    ax3.set_xlabel("Trading Days Ahead")
    ax3.set_ylabel("Simulated Price")
    ax3.legend(loc="upper left")
    ax3.grid(True, alpha=0.3)

    plt.tight_layout()
    output_file = f"{ticker}_vs_{benchmark}_Risk_Dashboard.png"
    plt.savefig(output_file, dpi=300)
    print(f"Saved dashboard to {output_file}")
    plt.show()


def main() -> None:
    parser = argparse.ArgumentParser(description="Quantitative Equity Risk & Volatility Analyzer")
    parser.add_argument("--ticker", type=str, help="Target equity ticker (e.g., AAPL, SHEL.L)")
    parser.add_argument("--benchmark", type=str, help="Benchmark index/ETF ticker (e.g., SPY, ^FTSE)")
    parser.add_argument("--period", type=str, default="2y", help="Lookback window (e.g., 1y, 2y, 5y)")
    parser.add_argument("--days", type=int, default=30, help="Monte Carlo horizon in trading days")
    parser.add_argument("--sims", type=int, default=5000, help="Number of Monte Carlo paths")
    args = parser.parse_args()

    # Interactive fallback if CLI flags aren't passed
    ticker = (args.ticker or input("Enter target ticker (e.g., AAPL, NVDA, AZN.L): ")).strip().upper()
    benchmark = (args.benchmark or input("Enter benchmark ticker (e.g., SPY, QQQ, ^FTSE): ")).strip().upper()

    if not ticker or not benchmark:
        print("Error: Both a target ticker and a benchmark ticker are required.")
        sys.exit(1)

    try:
        analyze_equity_risk(
            ticker=ticker,
            benchmark=benchmark,
            period=args.period,
            sim_days=args.days,
            n_sims=args.sims,
        )
    except ValueError as err:
        print(f"Data Error: {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()
