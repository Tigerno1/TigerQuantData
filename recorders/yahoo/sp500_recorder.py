

import yfinance as yf

from tiger_api.domains.yahoo.yahoo_us_index_1d_sp500 import YahooUSIndex1DSP500
from tiger_api.utils.data_converter import DataConverter

sp500 = yf.Ticker("^GSPC")
df = sp500.history(start="1950-01-01", interval="1d")

df.reset_index(inplace=True)
df["code"] = "GSPC"
df["date_"] = df["Date"].apply(lambda x: DataConverter.generate_date_(x, exchange="US"))
df["id"] = df.apply(lambda row: DataConverter.generate_id(row["code"], row["date_"]), axis=1)
df.columns = [col.lower() for col in df.columns]
df = df[["id", "code", "date_", "date", "open", "high", "low", "close", "volume"]]
print(df.head())
print(df.tail())
YahooUSIndex1DSP500.save_df(df)