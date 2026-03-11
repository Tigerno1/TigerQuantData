from sqlalchemy import create_engine, text
from typing import Dict, Any, Optional
import os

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
    def execute(cls, engine_key: str, base_dir: str, sql: str, params: Optional[dict]=None):
        engine = cls.get_engine(engine_key, base_dir)
        with engine.connect() as conn:
            return conn.execute(text(sql), params or {})
