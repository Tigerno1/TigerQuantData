import os
from datetime import datetime
import pandas as pd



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






