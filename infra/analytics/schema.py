# tiger_api/infra/duckdb/duckdb_manager.py
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any, Dict, Optional, Literal

import pandas as pd
import polars as pl
from sqlalchemy import create_engine, text

ReturnType = Literal["df", "pl", "dict", "rows"]

class DuckDBManager:
    _engine_dict: Dict[str, Any] = {}

    @classmethod
    def get_engine(cls, engine_key: str, base_dir: str):
        if engine_key in cls._engine_dict:
            return cls._engine_dict[engine_key]
        os.makedirs(base_dir, exist_ok=True)
        db_path = os.path.join(base_dir, f"{engine_key}.duckdb")
        engine = create_engine(f"duckdb:///{db_path}", echo=False, future=True)
        cls._engine_dict[engine_key] = engine
        return engine

    @classmethod
    def run(
        cls,
        engine_key: str,
        base_dir: str,
        sql: str,
        params: Optional[dict] = None,
        return_type: ReturnType = "df",
    ):
        engine = cls.get_engine(engine_key, base_dir)
        params = params or {}

        with engine.begin() as conn:
            if return_type == "df":
                return pd.read_sql(text(sql), conn, params=params)
            res = conn.execute(text(sql), params)

            if return_type == "rows":
                return res.fetchall()

            if return_type == "dict":
                rows = res.mappings().all()
                return [dict(r) for r in rows]

            if return_type == "pl":
                df = pd.DataFrame(res.mappings().all())
                return pl.DataFrame(df) if len(df) else None

            raise ValueError(f"Unsupported return_type: {return_type}")
