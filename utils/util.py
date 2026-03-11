from utils.data_converter import DataConverter
import pandas as pd
from datetime import datetime, timedelta
from sqlalchemy import select, and_, func as sa_func
import os

import logger 
logger.setup_logger(__name__)

def needs_update(model, session, days=1):
        query = select(sa_func.max(model.date_updated))
        result = session.execute(query)
        last_updated = result.scalar()

        if last_updated is None:
            return True

        interval = DataConverter.generate_utcnow() - last_updated
        return interval >= timedelta(days=days)

def df_needs_update(df, days=1):
    # 确保 'date_updated' 列存在
    if 'date_updated' not in df.columns:
        raise ValueError("'date_updated' column is required in the DataFrame")

    # 转换 'date_updated' 为 datetime 格式
    df['date_updated'] = pd.to_datetime(df['date_updated'])

    # 如果过滤后的数据为空，表示需要更新
    if df.empty:
        return True

    # 获取最后更新的时间
    last_updated = df['date_updated'].max()

    # 比较最后更新的时间与当前时间的间隔
    interval = DataConverter.generate_utcnow() - last_updated
    return interval >= timedelta(days=days)

class DownloadProgressTracker:
    def __init__(self, name: str, symbols: list[str], progress_dir="progress", max_idle_days=10):
        self.name = name
        self.progress_dir = os.path.join(progress_dir, name)
        self.all_file = os.path.join(self.progress_dir, "all.parquet")
        self.done_file = os.path.join(self.progress_dir, "done.parquet")
        self.time_file = os.path.join(self.progress_dir, "last_run.txt")
        self.max_idle_days = max_idle_days
        self.symbols = symbols
        self._init_files()

    def _init_files(self):
        os.makedirs(self.progress_dir, exist_ok=True)
        if not os.path.exists(self.all_file):
            pd.DataFrame({"symbol": self.symbols}).to_parquet(self.all_file, index=False)

        if self._need_reset():
            pd.DataFrame(columns=["symbol"]).to_parquet(self.done_file, index=False)

    def _need_reset(self):
        if not os.path.exists(self.time_file):
            return True
        with open(self.time_file) as f:
            last = datetime.fromisoformat(f.read().strip())
        return (datetime.now() - last).days > self.max_idle_days

    def get_remaining(self, max_count=1000) -> list[str]:
        df_all = pd.read_parquet(self.all_file)
        df_done = pd.read_parquet(self.done_file)
        remaining = df_all[~df_all["symbol"].isin(df_done["symbol"])]
        return remaining.head(max_count)["symbol"].tolist()

    def mark_done(self, symbols: list[str]):
        df_done = pd.read_parquet(self.done_file)
        df_new = pd.DataFrame({"symbol": symbols})
        df_all = pd.concat([df_done, df_new]).drop_duplicates()
        df_all.to_parquet(self.done_file, index=False)
        with open(self.time_file, "w") as f:
            f.write(datetime.now().isoformat())







if __name__ == "__main__":
    print(datetime.utcnow())
