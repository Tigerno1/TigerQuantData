import os
from sqlalchemy import create_engine, text

class DuckDBConn:
    _engines = {}

    @classmethod
    def _path(cls, engine_key: str) -> str:
        base_dir = os.environ.get("TIGER_DUCKDB_DIR", "data/duckdb")
        os.makedirs(base_dir, exist_ok=True)
        return os.path.join(base_dir, f"{engine_key}.duckdb")

    @classmethod
    def engine(cls, engine_key: str):
        eng = cls._engines.get(engine_key)
        if eng is None:
            eng = create_engine(f"duckdb:///{cls._path(engine_key)}", future=True)
            cls._engines[engine_key] = eng
        return eng

    @classmethod
    def exec(cls, engine_key: str, sql: str):
        eng = cls.engine(engine_key)
        with eng.begin() as conn:
            conn.execute(text(sql))
