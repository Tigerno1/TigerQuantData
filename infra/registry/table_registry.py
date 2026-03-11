# table_registry.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional, Literal, Tuple, Any, Iterable

from tiger_api.const import Frequency

"""
TableRegistry is a lightweight, in-process mapping from DatasetMeta to table_name.

✅ It does NOT manage:
- ORM model classes
- SQLAlchemy engines/sessions/binds
- multiprocessing state / bootstrap

It ONLY maps:
- table_name -> DatasetMeta
- (provider, region, sec_type, name, freq, variant) -> table_name

Design notes:
- Registration happens at process startup (e.g., saver init) via normal imports.
- Prevent silent overwrite: duplicate registration raises.
- Normalize 'freq' to a stable string key to avoid enum-vs-str mismatch.
- Normalize 'variant': treat "" as invalid; use None to represent "no variant".
"""


# ----------------------------
# Minimal per-table DatasetMeta
# ----------------------------

from dataclasses import dataclass
from typing import Optional, Literal, Dict, Tuple
from tiger_api.const import Frequency


@dataclass(frozen=True, slots=True)
class DatasetMeta:
    provider: str
    region: str
    sec_type: str
    freq:str
    name: str
    category: Literal["transition", "analytics"] = "transition"
    variant: Optional[str] = None

    # ----------------------------
    # Core tuple exports
    # ----------------------------

    def dataset_key(self) -> Tuple[str, str, str, str, str, Optional[str]]:
        """
        唯一 dataset 标识（用于 registry / 去重 / mapping）
        """
        return (
            self.provider,
            self.region,
            self.sec_type,
            self.name,
            str(self.freq),
            self.variant,
        )

    def engine_key(self) -> str:
        """
        DBManager / Saver 使用的 engine key
        """
        return f"{self.provider}_{self.region}_{self.sec_type}"

    def logical_key(self) -> Tuple[str, str, str]:
        """
        逻辑数据域（不含 dataset 粒度）
        """
        return self.provider, self.region, self.sec_type
    
    def get_freq(self) -> str:
        """
        Frequency as stable string
        """
        return str(self.freq)

    # ----------------------------
    # Structured export (dict)
    # ----------------------------

    def as_dict(self) -> Dict[str, Optional[str]]:
        """
        结构化输出（日志 / debug / JSON）
        """
        return {
            "provider": self.provider,
            "region": self.region,
            "sec_type": self.sec_type,
            "freq": str(self.freq),
            "name": self.name,
            "category": self.category,
            "variant": self.variant,
        }

    # ----------------------------
    # Human-readable helpers
    # ----------------------------

    def short_name(self) -> str:
        """
        e.g. balance_sheet@1q
        """
        return f"{self.name}"

    def full_name(self) -> str:
        """
        e.g. eod/us/stock/balance_sheet@1q
        """
        if self.variant:
            return f"{self.provider}_{self.region}_{self.sec_type}_{self.freq}_{self.name}_{self.variant}"
        return f"{self.provider}_{self.region}_{self.sec_type}_{self.freq}_{self.name}"

    def __str__(self) -> str:
        return self.full_name()


class TableRegistry:
    # table_name -> DatasetMeta
    _tables: Dict[str, DatasetMeta] = {}

    # (provider, region, sec_type, name, freq_str, variant) -> table_name
    _by_dataset: Dict[Tuple[str, str, str, str, str, Optional[str]], str] = {}

    # ---------- internal helpers ----------

    @staticmethod
    def _norm_freq(freq: Any) -> str:
        """
        Normalize Frequency to a stable string key.

        Handles:
        - Enum-like objects with .value
        - Plain strings
        """
        if freq is None:
            raise ValueError("freq must not be None")

        # enum-like
        v = getattr(freq, "value", None)
        if isinstance(v, str) and v:
            return v

        # already a string
        if isinstance(freq, str) and freq:
            return freq

        # last resort: str() but forbid empty
        s = str(freq).strip()
        if not s:
            raise ValueError(f"Invalid freq: {freq!r}")
        return s

    @staticmethod
    def _norm_variant(variant: Optional[str]) -> Optional[str]:
        """
        Normalize variant:
        - None is the canonical "no variant"
        - "" is not allowed (raise)
        - strip whitespace
        """
        if variant is None:
            return None
        v = str(variant).strip()
        if v == "":
            raise ValueError("variant cannot be empty string; use None instead")
        return v

    @classmethod
    def _make_key(
        cls,
        *,
        provider: str,
        region: str,
        sec_type: str,
        name: str,
        freq: Any,
        variant: Optional[str],
    ) -> Tuple[str, str, str, str, str, Optional[str]]:
        return (
            str(provider).strip(),
            str(region).strip(),
            str(sec_type).strip(),
            str(name).strip(),
            cls._norm_freq(freq),
            cls._norm_variant(variant),
        )

    # ---------- public API ----------

    @classmethod
    def register(cls, table_name: str, meta: DatasetMeta) -> None:
        """
        Register a table with its DatasetMeta.

        Raises:
        - RuntimeError on duplicate table_name or duplicate dataset key.
        - ValueError on invalid inputs (freq/variant etc.)
        """
        if not table_name or not str(table_name).strip():
            raise ValueError("table_name must be a non-empty string")

        table_name = str(table_name).strip()
        print("Registering table:", table_name)

        key = cls._make_key(
            provider=meta.provider,
            region=meta.region,
            sec_type=meta.sec_type,
            name=meta.name,
            freq=meta.freq,
            variant=meta.variant,
        )
        # Prevent silent overwrite: extremely important for debugging correctness
        if table_name in cls._tables:
            raise RuntimeError(
                f"Table already registered: {table_name!r}. Existing={cls._tables[table_name]!r}, New={meta!r}"
            )

        if key in cls._by_dataset:
            existing_table = cls._by_dataset[key]
            raise RuntimeError(
                f"Dataset key already registered for table {existing_table!r}. "
                f"Key={key!r}, NewTable={table_name!r}, NewMeta={meta!r}"
            )
        
        cls._tables[table_name] = meta
        cls._by_dataset[key] = table_name

    @classmethod
    def get(cls, table_name: str) -> DatasetMeta:
        """
        Get DatasetMeta by table_name.
        """
        try:
            return cls._tables[table_name]
        except KeyError as e:
            raise KeyError(f"Table not registered: {table_name!r}") from e

    @classmethod
    def find_table(
        cls,
        *,
        provider: str,
        region: str,
        sec_type: str,
        name: str,
        freq: Any,
        variant: Optional[str] = None,
    ) -> str:
        """
        Find a table_name by dataset dimensions.
        freq can be Frequency enum-like or str; will be normalized.
        """
        key = cls._make_key(
            provider=provider,
            region=region,
            sec_type=sec_type,
            name=name,
            freq=freq,
            variant=variant,
        )
        # try:
        return cls._by_dataset[key]
        # except KeyError as e:
        #     raise KeyError(f"Dataset key not registered: {key!r}") from e

    @classmethod
    def all(cls) -> Iterable[Tuple[str, DatasetMeta]]:
        """
        Iterate all registered tables: yields (table_name, DatasetMeta)
        """
        return cls._tables.items()

    @classmethod
    def clear(cls) -> None:
        """
        Clear registry (useful in tests).
        """
        cls._tables.clear()
        cls._by_dataset.clear()
