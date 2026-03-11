import pandas as pd
from tiger_api.utils.data_converter import DataConverter

def align_price_df_to_calendar(df, calendar_df, start, min_valid_days=60):
    if df.empty:
        return pd.DataFrame()

    df = df.copy()
    calendar_df = calendar_df.copy()

    # 日期统一为 datetime
    df["date_"] = pd.to_datetime(df["date_"])
    calendar_df["date_"] = pd.to_datetime(calendar_df["date_"])

    # 获取 code
    code = df["code"].iloc[0] if "code" in df.columns else None
    if pd.isna(code):
        raise ValueError("Missing or invalid 'code' in input df.")

    # 用 calendar 的 date_ 为主键进行对齐
    df.set_index("date_", inplace=True)
    calendar_df.set_index("date_", inplace=True)
    aligned = calendar_df.join(df, how="left")

    # 清除未上市前的价格（保持其他字段，如 code）
    first_valid = df.index.min()
    if pd.isna(first_valid):
        return pd.DataFrame()

    price_fields = ["open", "high", "low", "close"]
    aligned.loc[aligned.index < first_valid, price_fields] = None

    # 向前填充字段
    aligned["close"] = aligned["close"].ffill()
    aligned["code"] = aligned["code"].ffill()
    aligned["open"] = aligned["open"].fillna(aligned["close"])
    aligned["high"] = aligned["high"].fillna(aligned["close"])
    aligned["low"]  = aligned["low"].fillna(aligned["close"])
    aligned["volume"] = aligned["volume"].fillna(0)

    # 插入 dummy row（Backtrader 要求起始日前必须有一行）
    aligned.reset_index(inplace=True)
    dummy_date = pd.to_datetime(start) - pd.Timedelta(days=1)
    if dummy_date not in aligned["date_"].values:
        # 只从有效数据中取 dummy row
        valid_rows = aligned.dropna(subset=["code", "open", "high", "low", "close"])
        if valid_rows.empty:
            return pd.DataFrame()
        dummy_row = valid_rows.iloc[0].copy()
        dummy_row["date_"] = dummy_date
        dummy_row["volume"] = 0
        aligned = pd.concat([pd.DataFrame([dummy_row]), aligned], ignore_index=True)

    # 生成 id 字段
    aligned["id"] = aligned.apply(
        lambda row: DataConverter.generate_id(row["code"], row["date_"]),
        axis=1
    )

    # 最终清理，确保写入数据库不出错
    aligned = aligned.dropna(subset=["open", "high", "low", "close", "volume", "code", "date_", "id"])

    if aligned["close"].notna().sum() < min_valid_days:
        return pd.DataFrame()

    return aligned.sort_values("date_").reset_index(drop=True)
