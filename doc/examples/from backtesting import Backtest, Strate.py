#pip install backtesting

from backtesting import Backtest, Strategy
from backtesting.lib import crossover
import yfinance as yf
import pandas as pd

class MyMACrossover(Strategy):
    short_window = 10
    long_window = 20

    def init(self):
        price = self.data.Close
        self.sma_short = self.I(lambda x: pd.Series(x).rolling(self.short_window).mean(), price)
        self.sma_long = self.I(lambda x: pd.Series(x).rolling(self.long_window).mean(), price)

    def next(self):
        if crossover(self.sma_short, self.sma_long):
            self.buy()
        elif crossover(self.sma_long, self.sma_short):
            self.sell()

# 下载美股数据（你可以换成 SPY, TSLA 等）
data = yf.download("AAPL", start="2020-01-01", end="2025-01-01")
data = data.dropna()

# Flatten MultiIndex columns if yfinance returns them (e.g., in older versions or specific setups)
# Based on the kernel state, columns are a MultiIndex with ticker symbol in level 1.
data.columns = data.columns.droplevel(1)

bt = Backtest(data, MyMACrossover, cash=10000, commission=.002)
stats = bt.run()
print(stats)
bt.plot()

print("✅ backtesting installed successfully!")
data = yf.download("AAPL", start="2023-01-01", end="2025-01-01")
print(f"Downloaded {len(data)} days of AAPL data")