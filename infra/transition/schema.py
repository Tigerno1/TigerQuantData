from __future__ import annotations

from datetime import datetime
from dataclasses import dataclass
from typing import Union, Optional, List, Iterable, Any, Dict, Set

import pandas as pd
import polars as pl
from dateutil.parser import parse

from sqlalchemy import (
    Column,
    String,
    DateTime,
    Date,
    Index,
    and_,
    or_,
    distinct,
    select,
    insert,
    update,
)
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import joinedload

from tiger_api.infra.transition.db_manager import DBManager
from tiger_api.logger import get_logger
from tiger_api.utils.time_converter import TimeConverter
from tiger_api.infra.registry.table_registry import DatasetMeta

logger = get_logger(__name__)


class DatabaseError(RuntimeError):
    pass

@dataclass
class SaveStats:
    inserted: int = 0
    updated: int = 0
    skipped: int = 0

class BaseMixin:
    """
    ✅ 改动点：
    1) 强烈建议禁掉 return_type="orm"（避免 session_scope 关闭后的 DetachedInstanceError）
    2) 修复/增强 dict 返回：只在 session_scope 内 materialize，避免带出 session 的对象
    3) 更稳的 tuple/RowMapping 处理（不依赖 query._entities 这种内部属性）
    """
    __dateset_meta__: DatasetMeta = None  # 子类可覆盖

    @declared_attr
    def id(cls):
        return Column(String(32), primary_key=True)

    @declared_attr
    def date_created(cls):
        return Column(DateTime, index=True)

    @declared_attr
    def date_updated(cls):
        return Column(DateTime, index=True, default=TimeConverter.now_utc)

    @classmethod
    def _apply_filters(cls, query, filters: Optional[List]):
        if filters:
            for condition in filters:
                query = query.filter(condition)
        return query

    @classmethod
    def trim_to_model_fields(cls, data: dict) -> dict:
        """移除 dict 中所有不在 SQLAlchemy 模型字段中的键。"""
        model_keys = set(cls.__table__.columns.keys())
        extra_keys = set(data.keys()) - model_keys
        if extra_keys:
            logger.debug(f"[Trim] Dropping extra keys: {extra_keys}")
        return {k: v for k, v in data.items() if k in model_keys}

    @classmethod
    def _build_query(
        cls,
        query,
        code: Union[str, List[str], None],
        columns: Optional[List[str]],
        orders: Optional[List],
        limit: Optional[int],
        offset: Optional[int],
        filters: Optional[List],
    ):
        if code:
            if isinstance(code, str):
                query = query.filter(cls.code == code)
            elif isinstance(code, list):
                query = query.filter(cls.code.in_(code))

        query = cls._apply_filters(query, filters)

        if columns:
            selected_columns = [getattr(cls, col) for col in columns if hasattr(cls, col)]
            query = query.with_entities(*selected_columns)

        if orders:
            order_by_list = [
                getattr(cls, col).asc() if method == 1 else getattr(cls, col).desc()
                for col, method in orders
            ]
            query = query.order_by(*order_by_list)
        else:
            # 默认按 date_updated 升序（你原来就是这样）
            query = query.order_by(cls.date_updated.asc())

        if limit is not None:
            query = query.limit(limit)
        if offset is not None:
            query = query.offset(offset)

        return query

    @classmethod
    def _handle_return_type(cls, session, query, return_type="dict", include_relationships=False):
        # ✅ 强制禁用 ORM 输出，避免 session_scope 关闭后外部继续用 ORM 实例踩坑
        if return_type in ("orm", "instance"):
            raise ValueError(
                "return_type='orm' is disabled to avoid DetachedInstanceError. "
                "Use return_type in {'dict','df','pl'}."
            )

        if return_type == "df":
            df = pd.read_sql(query.statement, session.get_bind())
            return df if not df.empty else None

        if return_type == "pl":
            df = pd.read_sql(query.statement, session.get_bind())
            return pl.DataFrame(df) if not df.empty else None

        if return_type == "dict":
            if include_relationships:
                for rel in cls.__mapper__.relationships:
                    query = query.options(joinedload(rel.key))

            results = query.all()
            out: list[dict] = []

            for item in results:
                # ORM 实例
                if hasattr(item, "__table__"):
                    base = item.__dict__.copy()
                    base.pop("_sa_instance_state", None)
                    if include_relationships:
                        for rel_key in cls.__mapper__.relationships.keys():
                            base[rel_key] = getattr(item, rel_key)
                    out.append(base)
                    continue

                # SQLAlchemy Row / RowMapping
                if hasattr(item, "_mapping"):
                    out.append(dict(item._mapping))
                    continue

                # tuple/list（有些情况下 with_entities 会返回 tuple）
                if isinstance(item, (tuple, list)):
                    # 尝试从 statement 的列名推断 keys（较稳，不用 query._entities）
                    try:
                        keys = list(query.statement.columns.keys())
                        if len(keys) == len(item):
                            out.append(dict(zip(keys, item)))
                        else:
                            out.append({"_": list(item)})
                    except Exception:
                        out.append({"_": list(item)})
                    continue

                raise TypeError(f"Unsupported result type: {type(item)}")

            return out

        raise ValueError(f"Unsupported return_type: {return_type}")

    @classmethod
    def get_data(
        cls,
        code=None,
        columns=None,
        orders=None,
        limit=None,
        offset=None,
        filters=None,
        return_type="dict",
        include_relationships=False,
    ):
        if return_type == "df" and include_relationships:
            raise ValueError("include_relationships is not supported with return_type='df'.")

        try:
            with DBManager.session_scope(orm_cls=cls) as session:
                query = session.query(cls)
                query = cls._build_query(query, code, columns, orders, limit, offset, filters)
                return cls._handle_return_type(
                    session,
                    query,
                    return_type=return_type,
                    include_relationships=include_relationships,
                )
        except SQLAlchemyError as e:
            logger.error(f"Database error: {e}")
            raise DatabaseError(f"Failed to retrieve data: {e}") from e

    @classmethod
    def get_codes(cls, limit=None, filters=None):
        """
        ✅ 改动点：原来写法 query = session.query(cls); query.distinct(cls.code) 可能在不同 DB 上不一致
        这里统一：session.query(cls.code).distinct()
        """
        try:
            with DBManager.session_scope(orm_cls=cls) as session:
                query = session.query(cls.code)

                if filters:
                    query = cls._apply_filters(query, filters)

                query = query.distinct().order_by(cls.code.asc())

                if limit is not None:
                    query = query.limit(limit)

                return [c for (c,) in query.all()]
        except SQLAlchemyError as e:
            logger.error(f"Database error in BaseMixin.get_codes: {e}")
            raise DatabaseError("Failed to retrieve codes") from e

    @classmethod
    def _now(cls) -> datetime:
        from tiger_api.utils.time_converter import TimeConverter
        return TimeConverter.now_utc()

    @classmethod
    def engine_key(cls):
        return cls.__dateset_meta__.engine_key()
    
    @classmethod
    def _engine(cls):
        meta = cls.__dateset_meta__
        return DBManager._get_engine(meta.engine_key())
    
    @staticmethod
    def _trim(item: Dict[str, Any], cols: Set[str]) -> Dict[str, Any]:
        return {k: v for k, v in item.items() if k in cols}

    @staticmethod
    def _dedup_by_id(data: List[Dict[str, Any]], id_key: str) -> List[Dict[str, Any]]:
        unique: Dict[Any, Dict[str, Any]] = {}
        for item in data:
            if id_key in item:
                unique[item[id_key]] = item
        return list(unique.values())
    
    @classmethod
    def save_bulk(
        cls,
        data: List[Dict[str, Any]],
        *,
        force_update: bool = True,  # ✅ 建议默认 True
        chunk_size: int = 10000,
        id_key: str = "id",
        created_key: str = "date_created",
        updated_key: str = "date_updated",
    ) -> SaveStats:
        
        if not data:
            return SaveStats()

        table = cls.__table__
        cols: Set[str] = set(table.columns.keys())

        rows = cls._dedup_by_id(data, id_key)
        if not rows:
            return SaveStats()

        now = cls._now()
        stats = SaveStats()
        engine = cls._engine()

        for i in range(0, len(rows), chunk_size):
            batch = rows[i : i + chunk_size]
            batch_trimmed = [cls._trim(r, cols) for r in batch]
            batch_trimmed = [r for r in batch_trimmed if id_key in r]
            if not batch_trimmed:
                continue

            batch_ids = [r[id_key] for r in batch_trimmed]

            try:
                with engine.begin() as conn:
                    if not force_update:
                        # ⚠️ 不做去重检查会撞主键（如果你真要 False，建议加 existing 过滤）
                        to_insert = []
                        for r in batch_trimmed:
                            rr = dict(r)
                            rr.setdefault(created_key, now)
                            rr.setdefault(updated_key, now)
                            to_insert.append(rr)

                        if to_insert:
                            conn.execute(insert(table), to_insert)
                            stats.inserted += len(to_insert)
                        continue

                    existing_rows = conn.execute(
                        select(table).where(table.c[id_key].in_(batch_ids))
                    ).mappings().all()
                    existing_map = {r[id_key]: r for r in existing_rows}

                    to_insert: List[Dict[str, Any]] = []
                    to_update: List[Dict[str, Any]] = []

                    for r in batch_trimmed:
                        rid = r.get(id_key)
                        if rid is None:
                            continue

                        old = existing_map.get(rid)
                        if old is None:
                            rr = dict(r)
                            rr.setdefault(created_key, now)
                            rr.setdefault(updated_key, now)
                            to_insert.append(rr)
                            continue

                        changed_fields: Dict[str, Any] = {}
                        for k, v in r.items():
                            if k in {id_key, created_key, updated_key}:
                                continue
                            if old.get(k, object()) != v:
                                changed_fields[k] = v

                        if changed_fields:
                            changed_fields[updated_key] = now
                            changed_fields[id_key] = rid
                            to_update.append(changed_fields)
                        else:
                            stats.skipped += 1

                    if to_insert:
                        conn.execute(insert(table), to_insert)
                        stats.inserted += len(to_insert)

                    for upd in to_update:
                        rid = upd.pop(id_key)
                        conn.execute(update(table).where(table.c[id_key] == rid).values(**upd))
                    stats.updated += len(to_update)

            except Exception:
                logger.exception(
                    "bulk save failed",
                    extra={"orm": cls.__name__, "table": table.name, "engine_key": cls.engine_key()},
                )
                raise

        return stats
    
    @classmethod
    def save_list(
        cls,
        data: List[Dict[str, Any]],
        *,
        force_update: bool = True,  # ✅ 建议默认 True
        chunk_size: int = 10000,
        id_key: str = "id",
        created_key: str = "date_created",
        updated_key: str = "date_updated",
    ) -> SaveStats:
        if not data:
            return SaveStats()

        table = cls.__table__
        cols: Set[str] = set(table.columns.keys())
        now = cls._now()
        stats = SaveStats()
        engine = cls._engine()

        for i in range(0, len(data), chunk_size):
            batch = data[i : i + chunk_size]
            batch_trimmed = []
            for item in batch:
                if id_key not in item:
                    continue
                trimmed = cls._trim(item, cols)
                if id_key in trimmed:
                    batch_trimmed.append(trimmed)

            if not batch_trimmed:
                continue

            batch_ids = [r[id_key] for r in batch_trimmed]

            try:
                with engine.begin() as conn:
                    existing_rows = conn.execute(
                        select(table).where(table.c[id_key].in_(batch_ids))
                    ).mappings().all()
                    existing_map = {r[id_key]: r for r in existing_rows}

                    to_insert: List[Dict[str, Any]] = []
                    to_update: List[Dict[str, Any]] = []

                    for r in batch_trimmed:
                        rid = r[id_key]
                        old = existing_map.get(rid)

                        if old is None:
                            rr = dict(r)
                            rr.setdefault(created_key, now)
                            rr.setdefault(updated_key, now)
                            to_insert.append(rr)
                            continue

                        if not force_update:
                            stats.skipped += 1
                            continue

                        changed: Dict[str, Any] = {}
                        for k, v in r.items():
                            if k in {id_key, created_key, updated_key}:
                                continue
                            if old.get(k, object()) != v:
                                changed[k] = v

                        if changed:
                            changed[updated_key] = now
                            changed[id_key] = rid
                            to_update.append(changed)
                        else:
                            stats.skipped += 1

                    if to_insert:
                        conn.execute(insert(table), to_insert)
                        stats.inserted += len(to_insert)

                    for upd in to_update:
                        rid = upd.pop(id_key)
                        conn.execute(update(table).where(table.c[id_key] == rid).values(**upd))
                    stats.updated += len(to_update)

            except Exception:
                logger.exception(
                    "list save failed",
                    extra={"orm": cls.__name__, "table": table.name, "engine_key": cls.engine_key()},
                )
                raise

        return stats


    def save_pandas(
        cls,
        df: pd.DataFrame,
        *,
        chunk_size: int = 20000,
        if_exists: str = "append",
        method: str = "multi",
        index: bool = False,
        dtype: dict | None = None,
    ) -> int:
        if df is None or df.empty:
            return 0
        table = cls.__table__
        tablename = table.name
        engine = cls._engine()
        df2 = df.copy()
        try:
            df2.to_sql(
                name=tablename,
                con=engine,
                if_exists=if_exists,
                index=index,
                chunksize=chunk_size,
                method=method,
                dtype=dtype,
            )
            return len(df2)
        except Exception as e:
            if logger:
                logger.error(f"save_df failed for {tablename}: {e}", exc_info=True)
            raise



class DateMixin(BaseMixin):

    _INTRADAY_FREQ = {"tick", "1min", "5min", "15min", "30min", "1h", "4h"}
    _DAILY_PLUS_FREQ = {"1d", "1w", "1q", "ttm", "1y"}

    @classmethod
    def get_frequency(cls):
        meta = cls.__dateset_meta__
        return meta.get_freq() if meta is not None else None

    @declared_attr
    def code(cls):
        return Column(String(length=32), index=True)

    @declared_attr
    def date_(cls):
        freq = cls.get_frequency()
        if freq in cls._INTRADAY_FREQ:
            return Column(DateTime, index=True)
        if freq in cls._DAILY_PLUS_FREQ:
            return Column(Date, index=True)
        # 兜底：未知频率默认 DateTime
        return Column(DateTime, index=True)

    @declared_attr
    def __table_args__(cls):
        return (Index(f"{cls.__tablename__}_code_date_index", "code", "date_"),)

    @classmethod
    def convert_time(cls, dt, exchange):
        freq = cls.get_frequency()
        tc = TimeConverter(exchange)
        if freq in cls._INTRADAY_FREQ:
            return tc.to_utc(dt, src="exchange")
        if freq in cls._DAILY_PLUS_FREQ:
            return tc.to_date(dt)
        return dt

    @classmethod
    def _apply_time(cls, query, *, at=None, start=None, end=None, exchange_tz="UTC"):
        if at is not None:
            at_v = cls.convert_time(at, exchange_tz)
            return query.filter(cls.date_ == at_v)

        if start is not None:
            s = cls.convert_time(start, exchange_tz)
            query = query.filter(cls.date_ >= s)

        if end is not None:
            e = cls.convert_time(end, exchange_tz)
            query = query.filter(cls.date_ <= e)

        return query

    @classmethod
    def get_data(
        cls,
        code=None,
        start=None,
        end=None,
        at=None,
        columns=None,
        orders=None,  # ✅ 改动点：不要用可变默认值
        limit=None,
        offset=None,
        filters=None,
        return_type="dict",
        include_relationships=False,
        exchange_tz="UTC",
    ):
        try:
            with DBManager.session_scope(orm_cls=cls) as session:
                query = session.query(cls)

                query = cls._apply_time(query, at=at, start=start, end=end, exchange_tz=exchange_tz)

                # ✅ 默认按 date_ 降序/升序由你决定；你原来 orders=[("date_",0)]，这里保持原默认语义
                if orders is None:
                    orders = [("date_", 0)]

                query = cls._build_query(query, code, columns, orders, limit, offset, filters)

                return cls._handle_return_type(
                    session,
                    query,
                    return_type=return_type,
                    include_relationships=include_relationships,
                )
        except SQLAlchemyError as e:
            logger.error(f"Database error in DateMixin.get_data: {e}")
            raise DatabaseError("Failed to retrieve date-based data") from e

    @classmethod
    def get_codes(
        cls,
        code=None,
        start=None,
        end=None,
        at=None,
        orders=None,
        limit=None,
        filters=None,
        exchange_tz=None,
    ):
        try:
            with DBManager.session_scope(orm_cls=cls) as session:
                # ✅ 情况一：无任何筛选，直接查 distinct codes 最快
                if not any([code, start, end, filters]):
                    q = session.query(cls.code).distinct()
                    return [c for (c,) in q.all()]

                query = session.query(cls.code)

                query = cls._apply_time(query, at=at, start=start, end=end, exchange_tz=exchange_tz)

                if filters:
                    query = cls._apply_filters(query, filters)

                if code:
                    query = query.filter(cls.code.in_(code if isinstance(code, (list, tuple)) else [code]))

                query = query.distinct()

                if orders:
                    order_by_list = [
                        getattr(cls, col).asc() if method == 1 else getattr(cls, col).desc()
                        for col, method in orders
                    ]
                    query = query.order_by(*order_by_list)

                if limit is not None:
                    query = query.limit(limit)

                return [c for (c,) in query.all()]
        except SQLAlchemyError as e:
            logger.error(f"Database error in DateMixin.get_codes: {e}")
            raise DatabaseError("Failed to retrieve date-based codes") from e

    @classmethod
    def get_dates(cls, start=None, end=None, at=None, asc=True, exchange_tz=None, return_type: str = "list"):
        try:
            with DBManager.session_scope(orm_cls=cls) as session:
                query = session.query(distinct(cls.date_))
                query = cls._apply_time(query, at=at, start=start, end=end, exchange_tz=exchange_tz)
                query = query.order_by(cls.date_.asc() if asc else cls.date_.desc())

                result = [row[0] for row in query.all()]

                if return_type == "df":
                    return pd.DataFrame(result, columns=["date_"])
                if return_type == "list":
                    return result
                raise ValueError("return_type must be 'list' or 'df'")
        except SQLAlchemyError as e:
            logger.error(f"Database error in get_dates: {e}")
            raise DatabaseError("Failed to retrieve unique trading dates") from e


class ExchangeMixin(DateMixin):
    @declared_attr
    def exchange(cls):
        return Column(String(length=32), index=True)

    @classmethod
    def get_data(
        cls,
        code=None,
        exchange=None,
        start=None,
        end=None,
        at=None,
        columns=None,
        orders=None,
        limit=None,
        offset=None,
        filters=None,
        return_type="dict",
        include_relationships=False,
        exchange_tz=None,
    ):
        filters = list(filters or [])

        if exchange is not None:
            if isinstance(exchange, str):
                filters.append(cls.exchange == exchange)
            else:
                filters.append(cls.exchange.in_(list(exchange)))

        return super().get_data(
            code=code,
            start=start,
            end=end,
            at=at,
            columns=columns,
            orders=orders,
            limit=limit,
            offset=offset,
            filters=filters,
            return_type=return_type,
            include_relationships=include_relationships,
            exchange_tz=exchange_tz,
        )

    @classmethod
    def get_codes(
        cls,
        code=None,
        start=None,
        end=None,
        at=None,
        exchange=None,
        orders=None,
        limit=None,
        filters=None,
        exchange_tz=None,
    ):
        filters = list(filters or [])

        if exchange is not None and hasattr(cls, "exchange"):
            if isinstance(exchange, str):
                filters.append(cls.exchange == exchange)
            else:
                filters.append(cls.exchange.in_(list(exchange)))

        return super().get_codes(
            code=code,
            start=start,
            end=end,
            at=at,
            orders=orders,
            limit=limit,
            filters=filters,
            exchange_tz=exchange_tz,
        )


class EntityMixin(BaseMixin):
    @classmethod
    def get_codes(cls, exchange=None, delisted="both"):
        with DBManager.session_scope(orm_cls=cls) as session:
            query = session.query(cls.code)

            if exchange:
                if isinstance(exchange, str):
                    exchange = [exchange]
                query = query.filter(cls.exchange.in_(exchange))

            if delisted in (0, 1):
                query = query.filter(cls.delisted == delisted)
            elif delisted == "both":
                pass
            else:
                raise ValueError("delisted must be 0, 1, or 'both'")

            codes = query.distinct().order_by(cls.code).all()
            return [code for (code,) in codes]

    @classmethod
    def get_symbols(cls, exchange=None, delisted="both") -> list[str]:
        """
        ✅ 修复点：原来传参写成 exchanges=exchange，会 TypeError
        """
        codes = cls.get_codes(exchange=exchange, delisted=delisted)
        # ⚠️ 你这里用 exchange 变量拼接 symbol，如果 exchange 是 list，就会不对
        # 这里保持你原语义：如果 exchange 是单个字符串，用它拼后缀；否则只返回 code
        if isinstance(exchange, str):
            return [f"{code}.{exchange}" for code in codes]
        return list(codes)

    @classmethod
    def get_exchanges(cls):
        with DBManager.session_scope(orm_cls=cls) as session:
            return [x for (x,) in session.query(cls.exchange).distinct().all()]


class StartEndMixin(ExchangeMixin):
    @declared_attr
    def end_date(cls):
        return Column(DateTime, index=True)

    @classmethod
    def _apply_time(
        cls,
        query,
        *,
        at=None,
        start=None,
        end=None,
        exchange_tz=None,
        mode="overlap",  # "overlap" | "cover" | "not_end"
    ):
        # 1) 单点查询：at 落在 [date_, end_date]（end_date None 表示未结束）
        if at is not None:
            t = cls.convert_time(at, exchange_tz)
            return query.filter(and_(cls.date_ <= t, or_(cls.end_date.is_(None), cls.end_date >= t)))

        # 2) overlap：区间与 [date_, end_date] 有交集
        if mode == "overlap":
            s = cls.convert_time(start, exchange_tz) if start is not None else None
            e = cls.convert_time(end, exchange_tz) if end is not None else None

            if s is not None and e is not None:
                return query.filter(and_(cls.date_ <= e, or_(cls.end_date.is_(None), cls.end_date >= s)))

            if s is not None:
                return query.filter(and_(cls.date_ <= s, or_(cls.end_date.is_(None), cls.end_date >= s)))

            if e is not None:
                return query.filter(and_(cls.date_ <= e, or_(cls.end_date.is_(None), cls.end_date >= e)))

            return query

        # 3) cover：要求 [date_, end_date] 覆盖整个 [start, end]
        if mode == "cover":
            if start is None or end is None:
                raise ValueError("cover mode requires both start and end")

            s = cls.convert_time(start, exchange_tz)
            e = cls.convert_time(end, exchange_tz)

            return query.filter(and_(cls.date_ <= s, or_(cls.end_date.is_(None), cls.end_date >= e)))

        # 4) not_end：排除 “在 [start,end] 内结束” 的记录（你原来分支里 s/e 未定义，这里修复）
        if mode == "not_end":
            s = cls.convert_time(start, exchange_tz) if start is not None else None
            e = cls.convert_time(end, exchange_tz) if end is not None else None
            if s is None or e is None:
                raise ValueError("not_end mode requires both start and end")

            # 语义：end_date 为 None（未结束） 或 end_date < s（早就结束） 或 end_date > e（结束在区间之后）
            return query.filter(or_(cls.end_date.is_(None), cls.end_date < s, cls.end_date > e))

        raise ValueError(f"Unknown mode: {mode}")

    @classmethod
    def get_data(
        cls,
        code=None,
        exchange=None,
        start=None,
        end=None,
        at=None,
        columns=None,
        orders=None,
        limit=None,
        offset=None,
        filters=None,
        return_type="dict",
        include_relationships=False,
        exchange_tz=None,
        mode="overlap",
    ):
        try:
            with DBManager.session_scope(orm_cls=cls) as session:
                query = session.query(cls)

                if exchange:
                    if isinstance(exchange, str):
                        query = query.filter(cls.exchange == exchange)
                    else:
                        query = query.filter(cls.exchange.in_(list(exchange)))

                query = cls._apply_time(
                    query,
                    at=at,
                    start=start,
                    end=end,
                    exchange_tz=exchange_tz,
                    mode=mode,
                )

                query = cls._build_query(query, code, columns, orders, limit, offset, filters)

                return cls._handle_return_type(
                    session,
                    query,
                    return_type=return_type,
                    include_relationships=include_relationships,
                )
        except SQLAlchemyError as e:
            logger.error(f"Database error in StartEndMixin.get_data: {e}")
            raise DatabaseError("Failed to retrieve start-end data") from e


class IndexMixin(StartEndMixin):
    @classmethod
    def get_codes(cls):
        with DBManager.session_scope(orm_cls=cls) as session:
            query = session.query(cls.code).distinct()
            return [code for (code,) in query.all()]

    @classmethod
    def get_index(cls, date=None, start=None):
        def parse_date(d):
            if d is None or isinstance(d, datetime):
                return d
            try:
                return parse(d)
            except Exception as e:
                raise ValueError(f"Invalid date input: {d} — {e}")

        date = parse_date(date)
        start = parse_date(start)

        with DBManager.session_scope(orm_cls=cls) as session:
            query = session.query(cls.code)

            if date and not start:
                query = query.filter(and_(cls.start <= date, or_(cls.end == None, cls.end > date)))
            elif date and start:
                query = query.filter(and_(cls.start <= date, or_(cls.end == None, cls.end >= start)))
            else:
                return [row[0] for row in query.distinct().all()]

            return [row[0] for row in query.distinct().all()]
