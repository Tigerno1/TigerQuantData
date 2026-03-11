import polars as pl
from typing import Optional
from tiger_api.infra.registry.table_registry import TableKey, TableRegistry
from tiger_api.infra.analytics.duckdb_manager import DuckDBManager

class AnalyticsStore:
    def __init__(self, duckdb_dir: str, parquet_dir: str):
        self.duckdb_dir = duckdb_dir
        self.parquet_dir = parquet_dir

    def load(self, key: TableKey, where: Optional[str]=None, columns: Optional[list[str]]=None) -> pl.DataFrame:
        entry = TableRegistry.get(key)

        # 优先 Parquet 直读（更快、更便宜）
        path = entry.parquet_path
        if path:
            df = pl.scan_parquet(path)
            if where:
                # 简化：where 用 SQL 更方便；这里你也可以用 polars expr
                pass
            if columns:
                df = df.select(columns)
            return df.collect()

        # 如果没有 parquet_path，则从 duckdb 表读
        cols = "*" if not columns else ", ".join(columns)
        sql = f"SELECT {cols} FROM {entry.tablename}"
        if where:
            sql += f" WHERE {where}"
        res = DuckDBManager.execute(key.engine_key(), self.duckdb_dir, sql)
        # DuckDB SQLAlchemy 返回行；生产里更推荐 duckdb python 直接 fetch_arrow
        return pl.DataFrame(res.fetchall())

    def save_parquet(self, key: TableKey, df: pl.DataFrame, mode: str="overwrite"):
        entry = TableRegistry.get(key)
        path = entry.parquet_path
        if not path:
            raise ValueError("No parquet_path registered for this key")
        if mode == "overwrite":
            df.write_parquet(path)
        elif mode == "append":
            # 简化：append 推荐写分片文件 data_0001.parquet，再由 duckdb read_parquet('*.parquet')
            raise NotImplementedError("append: use partitioned files pattern")
        else:
            raise ValueError("mode must be overwrite/append")

    def copy_parquet_to_duckdb_table(self, key: TableKey, table: str):
        entry = TableRegistry.get(key)
        path = entry.parquet_path
        if not path:
            raise ValueError("No parquet_path")
        sql = f"""
        CREATE TABLE IF NOT EXISTS {table} AS SELECT * FROM read_parquet('{path}') LIMIT 0;
        INSERT INTO {table} SELECT * FROM read_parquet('{path}');
        """
        DuckDBManager.execute(key.engine_key(), self.duckdb_dir, sql)
