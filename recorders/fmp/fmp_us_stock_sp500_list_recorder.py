from datetime import datetime
import pandas as pd
import requests

def fetch_fmp_sp500(api_key):
    url = f"https://financialmodelingprep.com/api/v3/sp500_constituent?apikey={api_key}"
    response = requests.get(url)
    return pd.DataFrame(response.json())

# 比对并记录新增/剔除股票
def compare_and_log_changes(new_df, old_df, date):
    new_symbols = set(new_df["symbol"])
    old_symbols = set(old_df["code"])

    added = new_symbols - old_symbols
    removed = old_symbols - new_symbols

    print(f"🟢 Added on {date}: {added}")
    print(f"🔴 Removed on {date}: {removed}")