import os
from typing import Optional, List, Dict, Any, Type, Iterable
from contextlib import contextmanager

from sqlalchemy import create_engine, text, Table
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import DeclarativeMeta

from tiger_api.conf import DB_PATH
from tiger_api.infra.registry.table_registry import TableRegistry


class DBManager:
    """
    ✅ 职责边界（改后版本）
    - 只管：engine / sessionmaker / session_scope / transaction
    - 只管：table_name -> engine_key 的“路由”
    - 不管：table_name -> ORM class
    - 不管：metadata 缓存（需要时从 table/model 反取）

    ✅ 多进程约束（非常重要）
    - engine/sessionmaker 必须在“各自进程”内创建（不要从父进程传递 Engine）
    - 路由(__table_to_engine_key) 必须在“使用该进程”内初始化一次
      - 主进程：register_schema(...)（建表 + 路由登记）
      - saver 进程：ensure_saver_ready(...)（只登记路由，不建表）
      - worker 进程：不碰 DB，则无需任何 ensure
    """

    __engine_dict: Dict[str, Any] = {}                 # engine_key -> Engine
    __sessionmaker_dict: Dict[str, sessionmaker] = {}  # engine_key -> SessionFactory

    # Routing maps (process-local)
    __table_to_engine_key: Dict[str, str] = {}         # table_name -> engine_key
    __engine_key_to_tables: Dict[str, List[str]] = {}  # engine_key -> [table_name] (debug)

    __model_by_table: Dict[str, Type[Any]] = {}

    # ---------- Engine / SessionFactory ----------

    @classmethod
    def _get_engine(cls, engine_key: str):
        """
        进程内缓存：每个进程各自一份（spawn/fork 下都要求如此）。
        """
        eng = cls.__engine_dict.get(engine_key)
        if eng is not None:
            return eng

        engine = create_engine(
            DB_PATH.format(engine_key),
            echo=False,
            future=True,
        )
        cls.__engine_dict[engine_key] = engine
        cls.__sessionmaker_dict[engine_key] = sessionmaker(
            bind=engine,
            autoflush=False,
            autocommit=False,
            expire_on_commit=False,
            future=True,
        )
        return engine

    @classmethod
    def _get_sessionmaker(cls, engine_key: str) -> sessionmaker:
        sm = cls.__sessionmaker_dict.get(engine_key)
        if sm is None:
            cls._get_engine(engine_key)
            sm = cls.__sessionmaker_dict[engine_key]
        return sm

    @classmethod
    def get_session_by_engine(cls, engine_key: str) -> Session:
        SessionLocal = cls._get_sessionmaker(engine_key)
        return SessionLocal()

    @classmethod
    @contextmanager
    def session_scope_by_engine(cls, engine_key: str):
        """
        ORM 用：明确事务边界（commit/rollback/close）
        - 查询场景 commit 没副作用（但你也可以改成仅写入才 commit）
        """
        session = cls.get_session_by_engine(engine_key)
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    @classmethod
    @contextmanager
    def transaction(cls, engine_key: str):
        """
        Core 用：批量 insert 推荐走这里（更快）
        """
        engine = cls._get_engine(engine_key)
        with engine.begin() as conn:
            yield conn

    # ---------- Routing: table/model -> engine_key ----------

    @classmethod
    def get_engine_key_by_table(cls, table_name: str) -> str:
        ek = cls.__table_to_engine_key.get(table_name)
        if not ek:
            raise ValueError(
                f"No engine key registered for table: {table_name}. "
                f"Did you call register_schema(...) (main) or ensure_saver_ready(...) (saver)?"
            )
        return ek

    @classmethod
    def get_engine_key_by_model(cls, orm_cls: Type[DeclarativeMeta]) -> str:
        table_name = getattr(orm_cls, "__tablename__", None)
        if not table_name:
            raise ValueError(f"ORM class has no __tablename__: {orm_cls}")
        return cls.get_engine_key_by_table(table_name)

    @classmethod
    def get_session_by_model(cls, orm_cls: Type[DeclarativeMeta]) -> Session:
        return cls.get_session_by_engine(cls.get_engine_key_by_model(orm_cls))
    
    @classmethod
    def get_session_by_table(cls, table_name: str) -> Session:
        engine_key = cls.get_engine_key_by_table(table_name)  # 统一错误提示也在这里
        return cls.get_session_by_engine(engine_key)


    @classmethod
    def get_model_by_table(cls, table_name: str):
        model = cls.__model_by_table.get(table_name)
        if model is None:
            raise KeyError(
                f"Model not registered for table {table_name!r}. "
                f"Did you call register_schema() (which runs _register_mappings)?"
            )
        return model

    @classmethod
    @contextmanager
    def session_scope(cls, orm_cls: Type[DeclarativeMeta]):
        """
        保留原有 API：按 model 自动路由到正确的 engine_key。
        """
        engine_key = cls.get_engine_key_by_model(orm_cls)
        with cls.session_scope_by_engine(engine_key) as session:
            yield session

    # ---------- Internal: register routing + TableRegistry ----------

    @classmethod
    def _register_mappings(cls, engine_key: str, base):
        """
        幂等：按 table_name 去重登记路由 + TableRegistry 注册 meta。
        ✅ 允许被多次调用（同进程内幂等）
        ✅ 只做“路由登记/registry登记”，不做 create_all
        """
        cls.__engine_key_to_tables.setdefault(engine_key, [])

        for mapper in base.registry.mappers:
            orm_cls = mapper.class_
            table_name = mapper.local_table.name

            meta = getattr(orm_cls, "__dataset_meta__", None)
            if meta is None:
                raise RuntimeError(f"{orm_cls.__name__} missing __dataset_meta__")

            existing_engine_key = cls.__table_to_engine_key.get(table_name)
            if existing_engine_key is not None:
                # 如果同表被映射到不同 engine_key -> 直接报错（配置冲突）
                if existing_engine_key != engine_key:
                    raise RuntimeError(
                        f"Routing conflict: table {table_name!r} already mapped to {existing_engine_key}, "
                        f"new {engine_key}"
                    )
                # 同 engine_key 重复扫描 -> 幂等跳过
                continue

            cls.__table_to_engine_key[table_name] = engine_key
            cls.__engine_key_to_tables[engine_key].append(table_name)

            # ✅ model 登记（你原来想要的 “schema_by_table”，这里放 orm_cls 才对）
            cls.__model_by_table[table_name] = orm_cls

            # 只登记 table_name -> meta 关系（TableRegistry 内部负责冲突检查）
            TableRegistry.register(table_name, meta)


    @classmethod
    def register_schema(
        cls,
        provider: str,
        region: str,
        sec_type: str,
        base,
        *,
        tables: Optional[Iterable[Table]] = None,
        no_create: bool = False,
    ):
        """
        ✅ 主进程入口：建表 + 登记路由（允许只建指定 tables）
        """
        engine_key = f"{provider}_{region}_{sec_type}"
        engine = cls._get_engine(engine_key)
  
        cls._register_mappings(engine_key, base)

        if not no_create:
            if tables is None:
                base.metadata.create_all(engine)
            else:
                base.metadata.create_all(engine, tables=list(tables))
        return engine_key
    

    # ---------- Debug ----------

    @classmethod
    def log_pool_status(cls):
        from sqlalchemy.pool import Pool

        for db_name, engine in cls.__engine_dict.items():
            try:
                pool: Pool = engine.pool
                print(
                    f"[POOL {db_name}] size={pool.size()} checkedin={pool.checkedin()} "
                    f"checkedout={pool.checkedout()} overflow={pool.overflow()}"
                )
            except Exception as e:
                print(f"[POOL {db_name}] failed: {e}")

    # ---------- Export (DuckDB only) ----------

    @classmethod
    def export_table_to_parquet(
        cls,
        orm_cls: Type[DeclarativeMeta],
        parquet_path: str,
        where_clause: Optional[str] = None,
    ):
        table_name = orm_cls.__tablename__
        engine_key = cls.get_engine_key_by_table(table_name)

        engine = cls._get_engine(engine_key)
        os.makedirs(os.path.dirname(parquet_path), exist_ok=True)

        base_sql = f"SELECT * FROM {table_name}"
        if where_clause:
            base_sql += f" WHERE {where_clause}"

        copy_sql = text(f"COPY ({base_sql}) TO '{parquet_path}' (FORMAT PARQUET)")

        with engine.connect() as conn:
            conn.execute(copy_sql)

if __name__ == "__main__":
    from tiger_api.domains.eod.us.stock.base import Base 
    import tiger_api.domains.eod.us.stock.basics
    import tiger_api.domains.eod.us.stock.price
    import tiger_api.domains.eod.us.stock.fundamental
    import tiger_api.domains.eod.us.stock.technical
# import tiger_api.domains.eod.us.stock.financials  # balance_sheet 多半在这里
    print("mappers:", len(Base.registry.mappers))
    print("tables:", list(Base.metadata.tables.keys())[:20])
    DBManager.register_schema("eod", "us", "stock", Base)
    Model = DBManager.get_model_by_table("eod_us_stock_1d_price")
    print(Model)

    