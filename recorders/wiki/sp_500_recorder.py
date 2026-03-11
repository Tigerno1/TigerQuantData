import pandas as pd

link = (
    "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies#S&P_500_component_stocks"
)
df1 = pd.read_html(link, header=0)[0]

# Write to CSV
df1.to_csv("data/constituents.csv", index=False)

df2 = pd.read_html(link, header=[0,1])[1]
df2.columns = ['_'.join(col).strip() for col in df2.columns.values]

df2.to_csv("data/changes.csv", index=False)


# 提取 df1 中的字段（当前成分股，只有加入日期）
df1_ticker = df1[['Symbol', 'Date added']].copy()
df1_ticker.columns = ['ticker', 'start_date']
df1_ticker['end_date'] = None  # 当前未被移除
df1_ticker.to_csv("data/df1_cleaned.csv", index=False)

df2.columns = [col.strip() for col in df2.columns]

# 提取加入记录（date_added）
added = df2[['Date', 'Added_Ticker']].dropna()
added.columns = ['start_date', 'ticker']
added['date_removed'] = ''

# 提取移除记录（date_removed）
removed = df2[['Date', 'Removed_Ticker']].dropna()
removed.columns = ['end_date', 'ticker']
removed['date_added'] = ''

# 合并两个表
combined = pd.concat([added, removed], ignore_index=True)

# 统一日期格式
combined['start_date'] = pd.to_datetime(combined['start_date'], errors='coerce').dt.strftime('%Y-%m-%d')
combined['end_date'] = pd.to_datetime(combined['end_date'], errors='coerce').dt.strftime('%Y-%m-%d')

# 如果同一个 ticker 既加入又被移除，进行合并
final = combined.groupby('ticker').agg({
    'start_date': 'first',
    'end_date': 'first'
}).reset_index()

# 保存
final.to_csv("data/df2_cleaned.csv", index=False)
print("✅ 已保存为 data/df2_cleaned.csv，包含 ticker、sart_date、end_date")

df1_ticker = pd.read_csv("data/df1_cleaned.csv")
final = pd.read_csv("data/df2_cleaned.csv")

# 假设 df1_ticker 和 final 都已准备好，列名为 ['ticker', 'start_date', 'end_date']
# 确保日期列都是字符串，防止合并时出错
df1_ticker['start_date'] = df1_ticker['start_date'].astype(str)
df1_ticker['end_date'] = df1_ticker['end_date'].astype(str)
final['start_date'] = final['start_date'].astype(str)
final['end_date'] = final['end_date'].astype(str)

# 合并两表
merged = pd.concat([df1_ticker, final], ignore_index=True)

# 先按 ticker + start_date 去重，保留 end_date 有值的
merged.sort_values(by=['ticker', 'start_date', 'end_date'], ascending=[True, True, False], inplace=True)
merged = merged.drop_duplicates(subset=['ticker', 'start_date'], keep='first')

# 再按 ticker + end_date 去重，保留 start_date 有值的
merged.sort_values(by=['ticker', 'end_date', 'start_date'], ascending=[True, True, False], inplace=True)
merged = merged.drop_duplicates(subset=['ticker', 'end_date'], keep='first')

# 最终按 ticker、start_date 排序
merged = merged.sort_values(by=['ticker', 'start_date']).reset_index(drop=True)

# 清理字符串 "nan" 成为真正的 None（如果需要）
merged.replace({'nan': None, 'NaT': None, 'None': None}, inplace=True)

# 保存
merged.to_csv('data/sp500_combined_final.csv', index=False)
print("✅ 合并并清洗后的结果已保存为 data/sp500_combined_final.csv")


import pandas as pd

# 读取两个文件
df1 = pd.read_csv("data/sp500_combined_final.csv", dtype=str)
df2 = pd.read_csv("data/sp500_ticker_start_end.csv", dtype=str)

# 标准化 ticker 和去除末尾 Q（5位以上）
def clean_ticker(df):
    df['ticker'] = df['ticker'].str.upper()
    df['ticker'] = df['ticker'].apply(lambda x: x[:-1] if isinstance(x, str) and len(x) >= 5 and x.endswith("Q") else x)
    return df

df1 = clean_ticker(df1)
df2 = clean_ticker(df2)


def standardize_date(date_str):
    """将日期标准化为 YYYY-MM-DD 格式"""
    try:
        return pd.to_datetime(date_str, errors='coerce', dayfirst=False).strftime('%Y-%m-%d')
    except:
        return None

def merge_ticker_dates(df1: pd.DataFrame, df2: pd.DataFrame) -> pd.DataFrame:
    # 统一 ticker 格式 & 标准化日期
    for df in [df1, df2]:
        df['ticker'] = df['ticker'].str.upper()
        df['start_date'] = df['start_date'].apply(standardize_date)
        df['end_date'] = df['end_date'].apply(standardize_date)

    # 合并两个表
    combined = pd.concat([df1, df2], ignore_index=True)

    # 去除完全重复项
    combined.drop_duplicates(subset=['ticker', 'start_date', 'end_date'], inplace=True)

    # 步骤1：根据 ticker+start_date 去重，优先保留有 end_date 的记录
    combined.sort_values(by='end_date', ascending=False, inplace=True)
    step1 = combined.drop_duplicates(subset=['ticker', 'start_date'], keep='first')

    # 步骤2：根据 ticker+end_date 去重，优先保留有 start_date 的记录
    step1.sort_values(by='start_date', ascending=False, inplace=True)
    step2 = step1.drop_duplicates(subset=['ticker', 'end_date'], keep='first')

    # 重置索引
    step2 = step2[['ticker', 'start_date', 'end_date']].reset_index(drop=True)
    print_duplicated_tickers(step2)
    return step2

def print_duplicated_tickers(df: pd.DataFrame):
    """
    打印在 df 中出现超过一次的 ticker 及其所有记录。
    """
    duplicated_tickers = df['ticker'][df['ticker'].duplicated(keep=False)]
    repeated_df = df[df['ticker'].isin(duplicated_tickers.unique())]

    if repeated_df.empty:
        print("✅ 所有 ticker 都是唯一的。")
    else:
        print("⚠️ 以下 ticker 出现多次：")
        print(repeated_df.sort_values(by=['ticker', 'start_date', 'end_date']).to_string(index=False))

# df_total = merge_ticker_dates(df1, df2)

# df_total.to_csv("data/final.csv", index=False)

def merge_close_end_dates(df: pd.DataFrame, max_gap_days=15) -> pd.DataFrame:
    """
    对于 ticker 相同的记录中：
    - 一条有完整 start+end，另一条只有 end，
    - 且两个 end_date 相差在 max_gap_days 天以内，
    合并为一条完整记录，end_date 取较晚的。
    """
    df['start_date'] = pd.to_datetime(df['start_date'], errors='coerce')
    df['end_date'] = pd.to_datetime(df['end_date'], errors='coerce')

    merged_rows = []
    to_drop = set()

    grouped = df.groupby('ticker')

    for ticker, group in grouped:
        group = group.sort_values(by='end_date')

        full_rows = group[group['start_date'].notnull() & group['end_date'].notnull()]
        end_only_rows = group[group['start_date'].isnull() & group['end_date'].notnull()]

        if len(full_rows) == 1 and len(end_only_rows) == 1:
            full = full_rows.iloc[0]
            end_only = end_only_rows.iloc[0]

            gap = abs((full['end_date'] - end_only['end_date']).days)
            if gap <= max_gap_days:
                merged_rows.append({
                    'ticker': ticker,
                    'start_date': full['start_date'],
                    'end_date': max(full['end_date'], end_only['end_date'])
                })
                to_drop.update([full.name, end_only.name])

    df_remaining = df.drop(index=to_drop)
    df_merged = pd.DataFrame(merged_rows)
    return pd.concat([df_remaining, df_merged], ignore_index=True)

df1 = pd.read_csv("data/final.csv")
df1['start_date'] = pd.to_datetime(df1['start_date'], errors='coerce')
df1['end_date'] = pd.to_datetime(df1['end_date'], errors='coerce')

merged = merge_close_end_dates(df1)
merged.to_csv("data/merged.csv", index=False)

from utils.data_converter import DataConverter 
from tiger_api.domains.fmp.us.stock_profile import FMPUSStockSP500List
df = pd.read_csv("data/merged.csv")  # 假设你已将原始表格保存为CSV

df["start"] = df["start_date"].apply(
    lambda d: DataConverter.generate_date_(exchange="US", time=d) if pd.notnull(d) else None
)

df['end'] = df["end_date"].apply(
    lambda d: DataConverter.generate_date_(exchange="US", time=d) if pd.notnull(d) else None
)
df["id"] = df.apply(lambda row: DataConverter.generate_id(row["code"], row["start_date"]), axis=1)

df["date_created"] = DataConverter.generate_utcnow()
df["date_updated"] = DataConverter.generate_utcnow()


data = FMPUSStockSP500List.get_sp500("2023-01-01")
print(len(data))