import os
from typing import Dict, Any, Optional
from sqlalchemy import create_engine, text

from registry.table_registry import TableRegistry


class AnalyticsEngine:
    _engines: Dict[str, Any] = {}
    _datasets: Dict[str, Dict[str, Any]] = {}

    # ---------- engine ----------

    @classmethod
    def get_engine(cls, engine_key: str, base_dir: str):
        if engine_key in cls._engines:
            return cls._engines[engine_key]

        os.makedirs(base_dir, exist_ok=True)
        db_path = os.path.join(base_dir, f"{engine_key}.duckdb")
        engine = create_engine(f"duckdb:///{db_path}", future=True)
        cls._engines[engine_key] = engine
        return engine

    @classmethod
    def run(cls, engine_key: str, base_dir: str, sql: str, params: Optional[dict] = None):
        engine = cls.get_engine(engine_key, base_dir)
        with engine.begin() as conn:
            return conn.execute(text(sql), params or {})

    # ---------- registry build ----------

    @classmethod
    def build_registry(cls, parquet_base_dir: str = "parquet", reset: bool = True):
        """
        从 TableRegistry 构建 analytics catalog
        """
        if reset:
            cls._datasets = {}

        for table_name, meta in TableRegistry.all():
            if getattr(meta, "category", None) != "analytics":
                continue

            key = cls.make_key(meta)

            parquet_path = os.path.join(
                parquet_base_dir,
                meta.provider,
                meta.region,
                meta.sec_type,
                meta.freq,
                f"{meta.name}.parquet",
            )

            cls._datasets[key] = {
                "key": key,
                "table": table_name,
                "meta": meta,
                "parquet_path": parquet_path,
            }

        return cls._datasets

    @staticmethod
    def make_key(meta) -> str:
        return ".".join(
            str(x).lower().strip()
            for x in [meta.provider, meta.region, meta.sec_type, meta.freq, meta.name]
        )

    @classmethod
    def get_dataset(cls, key: str) -> Dict[str, Any]:
        k = key.lower().strip()
        if k not in cls._datasets:
            raise KeyError(f"Analytics dataset not found: {key}")
        return cls._datasets[k]

    # ---------- duckdb actions ----------

    @classmethod
    def register_parquet_view(
        cls,
        engine_key: str,
        base_dir: str,
        dataset_key: str,
        view_name: Optional[str] = None,
    ):
        ds = cls.get_dataset(dataset_key)
        view = view_name or ds["meta"].name
        parquet = ds["parquet_path"]

        cls.run(
            engine_key,
            base_dir,
            f"""
            CREATE OR REPLACE VIEW {view}
            AS SELECT * FROM read_parquet('{parquet}')
            """
        )

    @classmethod
    def materialize(
        cls,
        engine_key: str,
        base_dir: str,
        target_table: str,
        select_sql: str,
    ):
        cls.run(
            engine_key,
            base_dir,
            f"CREATE OR REPLACE TABLE {target_table} AS {select_sql}"
        )

    @classmethod
    def export_parquet(
        cls,
        engine_key: str,
        base_dir: str,
        select_sql: str,
        parquet_path: str,
    ):
        os.makedirs(os.path.dirname(parquet_path), exist_ok=True)
        cls.run(
            engine_key,
            base_dir,
            f"COPY ({select_sql}) TO '{parquet_path}' (FORMAT PARQUET)"
        )
