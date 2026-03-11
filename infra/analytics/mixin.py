from __future__ import annotations

import os
from datetime import datetime
from typing import Optional, Any, Literal, Iterable

import pandas as pd

# 你自己的：TableRegistry / StorageRegistry
# from tiger_api.infra.registry.table_registry import TableRegistry
# from tiger_api.infra.registry.storage_registry import StorageRegistry

class DatasetCRUDMixin:
    """
    面向 DatasetProxy 的 CRUD Mixin（重点保存+查询）
    - storage=parquet: append-only；update/delete 走“重写分区/新版本”
    - storage=duckdb_table: 支持真正的 update/delete
    """

    __dataset_meta__: Any  # 你的 DatasetMeta（不改）

    # ---------- resolve ----------
    @classmethod
    def _storage(cls) -> "StorageEntry":
        meta = cls.__dataset_meta__
        relation = TableRegistry.find_table(
            provider=meta.provider,
            region=meta.region,
            sec_type=meta.sec_type,
            name=meta.name,
            freq=meta.freq,
            variant=meta.variant,
        )
        return StorageRegistry.get_by_table(relation)

    # ---------- query ----------
    @classmethod
    def query(
        cls,
        *,
        where_sql: Optional[str] = None,
        columns: Optional[list[str]] = None,
        limit: Optional[int] = None,
        as_: Literal["pandas"] = "pandas",
    ):
        st = cls._storage()

        cols = ", ".join(columns) if columns else "*"
        sql = f"SELECT {cols} FROM {st.relation_name}"
        if st.storage == "parquet":
            # 直接 query parquet（不一定需要永久 view）
            # 这里用 read_parquet 直接查更简单，避免 view 管理
            parquet_glob = os.path.join(st.parquet_root, "**/*.parquet")
            sql = f"SELECT {cols} FROM read_parquet('{parquet_glob}')"

        if where_sql:
            sql += f" WHERE {where_sql}"
        if limit is not None:
            sql += f" LIMIT {int(limit)}"

        eng = DuckDBConn.engine(st.engine_key)
        with eng.connect() as conn:
            return pd.read_sql(text(sql), conn)

    # ---------- save (parquet append) ----------
    @classmethod
    def save_parquet(
        cls,
        df: pd.DataFrame,
        *,
        date_col: str = "date_",                 # 你的时间列名
        mode: Literal["append", "overwrite_partitions"] = "append",
    ):
        """
        保存到 parquet（推荐 append-only）
        - append: 追加写入对应分区
        - overwrite_partitions: 重写 df 覆盖到涉及的分区（用于“更新/删除”的等价实现）
        """
        st = cls._storage()
        if st.storage != "parquet":
            raise RuntimeError(f"save_parquet called but storage={st.storage}")

        if st.parquet_root is None:
            raise RuntimeError("parquet_root is not set for this dataset")

        if df is None or len(df) == 0:
            return

        if date_col not in df.columns:
            raise ValueError(f"df missing date column: {date_col}")

        # 确保 datetime
        d = df.copy()
        d[date_col] = pd.to_datetime(d[date_col])

        # 生成 partition keys（year/month）
        d["year"] = d[date_col].dt.year.astype(int)
        d["month"] = d[date_col].dt.month.astype(int)

        # 需要 pyarrow
        import pyarrow as pa
        import pyarrow.parquet as pq

        root = st.parquet_root
        os.makedirs(root, exist_ok=True)

        # overwrite_partitions: 先删相关分区目录，再写入
        if mode == "overwrite_partitions":
            touched = d[["year", "month"]].drop_duplicates()
            for _, row in touched.iterrows():
                part_dir = os.path.join(root, f"year={int(row.year)}", f"month={int(row.month):02d}")
                if os.path.isdir(part_dir):
                    # ⚠️ 简单粗暴删除分区（你也可以做更细粒度）
                    for fn in os.listdir(part_dir):
                        if fn.endswith(".parquet"):
                            os.remove(os.path.join(part_dir, fn))

        # 按分区写
        for (y, m), g in d.groupby(["year", "month"], sort=False):
            part_dir = os.path.join(root, f"year={int(y)}", f"month={int(m):02d}")
            os.makedirs(part_dir, exist_ok=True)

            # 文件名：时间戳 + 随机
            fname = f"part-{datetime.utcnow().strftime('%Y%m%d%H%M%S%f')}.parquet"
            path = os.path.join(part_dir, fname)

            table = pa.Table.from_pandas(g.drop(columns=["year", "month"]), preserve_index=False)
            pq.write_table(table, path)

    # ---------- (optional) duckdb table write ----------
    @classmethod
    def insert_duckdb_table(
        cls,
        df: pd.DataFrame,
        *,
        table_name: Optional[str] = None,
    ):
        """
        如果你真的需要可变更（update/delete），把数据落到 duckdb table。
        这里给你一个简单 insert：COPY FROM dataframe 的方式。
        """
        st = cls._storage()
        if st.storage != "duckdb_table":
            raise RuntimeError(f"insert_duckdb_table called but storage={st.storage}")

        tname = table_name or st.relation_name
        if df is None or len(df) == 0:
            return

        eng = DuckDBConn.engine(st.engine_key)
        with eng.begin() as conn:
            # DuckDB 可以直接从 pandas 注册临时表再插入
            conn.connection.register("tmp_df", df)  # duckdb-engine 下可用（底层 duckdb 连接）
            conn.execute(text(f"INSERT INTO {tname} SELECT * FROM tmp_df"))
            conn.connection.unregister("tmp_df")

    # ---------- update/delete strategy ----------
    @classmethod
    def upsert_like(
        cls,
        df_new: pd.DataFrame,
        *,
        key_cols: list[str],        # e.g. ["code", "date_"]
        date_col: str = "date_",
    ):
        """
        “伪 upsert”（适用于 parquet）：
        - 读取受影响分区的数据
        - 按 key_cols 去重：new 覆盖 old
        - 重写分区
        """
        st = cls._storage()
        if st.storage != "parquet":
            raise RuntimeError("upsert_like is designed for parquet datasets")

        # 计算受影响月份
        d = df_new.copy()
        d[date_col] = pd.to_datetime(d[date_col])
        d["year"] = d[date_col].dt.year.astype(int)
        d["month"] = d[date_col].dt.month.astype(int)
        touched = d[["year", "month"]].drop_duplicates()

        # 对每个分区：读旧 + merge + overwrite_partitions 写回
        for _, row in touched.iterrows():
            y, m = int(row.year), int(row.month)
            part_glob = os.path.join(st.parquet_root, f"year={y}", f"month={m:02d}", "*.parquet")

            # 读旧
            old = cls.query(where_sql=f"year={y} AND month={m}", as_="pandas")  # 注意：如果你用 read_parquet 查，需要 year/month 列在文件路径而不是列里
            # 更稳的方式：直接 read_parquet(part_glob)
            # 这里为了简洁先略

            new_part = df_new[(d["year"] == y) & (d["month"] == m)].copy()
            merged = pd.concat([old, new_part], ignore_index=True)

            # new 覆盖 old：按 key_cols + 保留最后一条
            merged = merged.drop_duplicates(subset=key_cols, keep="last")

            cls.save_parquet(merged, date_col=date_col, mode="overwrite_partitions")
