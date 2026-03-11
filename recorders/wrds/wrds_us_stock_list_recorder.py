import wrds
import pandas as pd

from tiger_api.utils.data_converter import DataConverter
from tiger_api.domains.wrds.tickers_list import WRDSUSStockBasics
# db = wrds.Connection(wrds_username='xuyz8', wrds_password='Xyz19960776#26')
# tables = db.list_tables(library='crsp')
# df = db.get_table(library='crsp', table='stocknames')
# df.to_csv('crsp_stocknames.csv', index=False)
df = pd.read_csv('crsp_stocknames.csv')

col_map = {
    "permno":   "permno",
    "namedt":   "start_date",                # 公司名称生效起始
    "nameenddt":"end_date",                  # 公司名称生效终止
    "shrcd":    "share_type_code",
    "exchcd":   "exchange_code",
    "siccd":    "sic_code",
    "ncusip":   "normalized_cusip",
    "ticker":   "code",                      # ← ticker 改成 code
    "comnam":   "company_name",
    "shrcls":   "share_class",
    "permco":   "permco",
    "hexcd":    "historical_exchange_code",
    "cusip":    "cusip",
    "st_date":  "record_start_date",
    "end_date": "record_end_date",
    "namedum":  "name_change_dummy"
}

# exchange_map = {
#     -2: "Halted",
#     -1: "Suspended",
#      0: "Not trading",
#      1: "NYSE",
#      2: "AMEX",
#      3: "NASDAQ",
#      4: "NYSE Arca",
#      5: "Mutual Funds",
#      10: "Boston",
#      13: "Chicago",
#      16: "Pacific",
#      17: "Philadelphia",
#      19: "Toronto",
#      20: "OTCBB",
#      31: "BATS",
#      32: "IEX",
#      33: "MEMX"
# }


# 3️⃣ 执行重命名
df = df.rename(columns=col_map)

df["id"] = df.apply(
    lambda row: DataConverter.generate_id(row["start_date"], row["code"]), axis=1
)
df["start"] = df["start_date"].apply(lambda x: DataConverter.generate_date_(x, exchange="US"))
df["end"] = df["end_date"].apply(lambda x: DataConverter.generate_date_(x, exchange="US"))

WRDSUSStockBasics.save_df(df)