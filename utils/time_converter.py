from typing import Union, Optional, Tuple, Literal, Dict
from zoneinfo import ZoneInfo
from datetime import date, time, datetime, timezone
import re
import calendar
from dataclasses import dataclass
from dateutil import parser
from dateutil.tz import gettz

# 交易所与时区的映射
EXCHANGE_TZ = {
    "UTC": "UTC",
    "US":"America/New_York",
    "US_STOCK": "America/New_York",
    "NYSE": "America/New_York",
    "NASDAQ": "America/New_York",
    "AU": "Australia/Sydney",
    "LSE": "Europe/London",
    "JPX": "Asia/Tokyo",
    "SSE": "Asia/Shanghai",
    "HKEX": "Asia/Hong_Kong",
    "EURONEXT": "Europe/Paris",
    "XETRA": "Europe/Berlin",
    "SIX": "Europe/Zurich",
    "BSE": "Asia/Kolkata",
    "NSE": "Asia/Kolkata",
    "ASX": "Australia/Sydney",
    "TSX": "America/Toronto",
    "SGX": "Asia/Singapore",
    "KRX": "Asia/Seoul",
    "JSE": "Africa/Johannesburg",
    "MOEX": "Europe/Moscow",
    "B3": "America/Sao_Paulo",
    "BMV": "America/Mexico_City",
    "NZX": "Pacific/Auckland",
    "ISE": "Europe/Dublin",
    "OMX": "Europe/Stockholm",
    "OSE": "Europe/Oslo",
    "WBAG": "Europe/Vienna",
    "BME": "Europe/Madrid",
    "AEX": "Europe/Amsterdam",
    "BEL": "Europe/Brussels",
    "LISB": "Europe/Lisbon",
    "CPH": "Europe/Copenhagen",
    "MIL": "Europe/Rome",
    "HAM": "Europe/Berlin",
    "STU": "Europe/Berlin",
    "FSE": "Europe/Berlin",
    "TASE": "Asia/Jerusalem",
    "FOREX": "UTC",
    "MU": "Europe/Berlin",         # Munich Exchange
    "BE": "Europe/Berlin",         # Berlin Exchange
    "F": "Europe/Berlin",          # Frankfurt Exchange
    "STU": "Europe/Berlin",        # Stuttgart Exchange
    "MX": "America/Mexico_City",   # Mexican Exchange
    "HA": "Europe/Berlin",         # Hanover Exchange
    "AU": "Australia/Sydney",      # Australian Exchange
    "SG": "Asia/Singapore",        # Singapore Exchange
    "INDX": "UTC",                 # Indexes
    "US": "America/New_York",      # USA Stocks
    "KLSE": "Asia/Kuala_Lumpur",   # Kuala Lumpur Exchange
    "FUND": "UTC",                 # Funds
    "BSE": "Asia/Kolkata",         # Bombay Exchange
    "DU": "Europe/Berlin",         # Dusseldorf Exchange
    "LSE": "Europe/London",        # London Exchange
    "PA": "Europe/Paris",          # Euronext Paris
    "XETRA": "Europe/Berlin",      # XETRA Exchange
    "NSE": "Asia/Kolkata",         # NSE (India)
    "HK": "Asia/Hong_Kong",        # Hong Kong Exchange
    "MI": "Europe/Rome",           # Borsa Italiana
    "SW": "Europe/Zurich",         # SIX Swiss Exchange
    "HM": "Europe/Berlin",         # Hamburg Exchange
    "TO": "America/Toronto",       # Toronto Exchange
    "ST": "Europe/Stockholm",      # Stockholm Exchange
    "OL": "Europe/Oslo",           # Oslo Stock Exchange
    "AS": "Europe/Amsterdam",      # Euronext Amsterdam
    "CO": "Europe/Copenhagen",     # Copenhagen Exchange
    "LS": "Europe/Lisbon",         # Euronext Lisbon
    "KO": "Asia/Seoul",            # Korea Stock Exchange
    "SS": "Asia/Shanghai",         # Shanghai Exchange
    "TW": "Asia/Taipei",           # Taiwan Exchange
    "SA": "America/Sao_Paulo",     # Sao Paolo Exchange
    "BR": "Europe/Brussels",       # Euronext Brussels
    "MC": "Europe/Madrid",         # Madrid Exchange
    "VI": "Europe/Vienna",         # Vienna Exchange
    "NZ": "Pacific/Auckland",      # New Zealand Exchange
    "FX": "UTC",                   # FOREX
    "IL": "Europe/London",         # London IL
    "IR": "Europe/Dublin",         # Irish Exchange
    "MCX": "Europe/Moscow",        # MICEX Russia
    "OTC": "America/New_York",     # OTC Market
    "NX": "Europe/Amsterdam",      # ETF-Euronext
    "JSE": "Africa/Johannesburg",  # Johannesburg Exchange
}


# --------------------------
# DateConverter (date-only)
# --------------------------
DateTimeLike = Union[date, datetime, str, int, float, None]

@dataclass
class DateConverter:
    """
    只负责 date 相关转换：
    - 输入可以是 date / datetime / str
    - 输出是 UTC date
    """
    value: date | datetime | str

    def _resolve_tz(self, exchange_code: Optional[str], tzinfo: Optional[str]):
        """
        用于解释 naive datetime / naive date-only 输入属于哪个时区。
        """
        if exchange_code is not None:
            tz_str = EXCHANGE_TZ.get(exchange_code.upper())
            if not tz_str:
                raise ValueError(f"Unknown exchange_code: {exchange_code}")
        elif tzinfo is not None:
            tz_str = tzinfo
        else:
            tz_str = "UTC"

        tz = gettz(tz_str)
        if tz is None:
            raise ValueError(f"Invalid timezone: {tz_str}")
        return tz

        
    def _parse_datetime_string(self, s: str) -> datetime:
        """
        Parse string to datetime.
        - 若字符串携带 tz / 时间 → tz-aware or naive datetime
        - 若是纯日期 → datetime at 00:00:00
        """
        s = s.strip()

        # YYYY
        if len(s) == 4 and s.isdigit():
            return datetime(int(s), 1, 1)

        # YYYY-MM
        if len(s) == 7 and s[4] == "-":
            y, m = map(int, s.split("-"))
            return datetime(y, m, 1)

        # YYYY-MM-DD
        if len(s) == 10 and s[4] == "-" and s[7] == "-":
            return datetime.fromisoformat(s)

        # datetime string (可能带 tz)
        try:
            return parser.isoparse(s)
        except Exception:
            raise ValueError(f"Invalid date/datetime string: {s}")

    def to_utc_date_naive(
        self, 
        exchange_code: 
        str = None, 
        tzinfo: str = None,
        *,
        strict_naive: bool = True,
        conflict: str = "error",  # "error" | "prefer_input" | "prefer_param"
    ) -> date:
        """
        规则：
        exchange 本地日期 local_date 的 00:00:00 -> 转 UTC -> 取 .date()
        """
        v = self.value
        if v is None:
            return datetime.now(timezone.utc).replace(tzinfo=None).date()
        if isinstance(v, str):
            v = self._parse_datetime_string(v)

        if v.tzinfo is not None:
            tz = v.tzinfo
            if exchange_code is not None or tzinfo is not None:
                param_tz = self._resolve_tz(exchange_code, tzinfo)
                # tzinfo 对象比较有时不可靠，用 utcoffset 对比更稳一点
                if (v.utcoffset() != v.replace(tzinfo=param_tz).utcoffset()):
                    if conflict == "error":
                        raise ValueError(
                            f"Timezone conflict: input tz={tz} vs param tz={param_tz}. "
                            f"Set conflict='prefer_input' or conflict='prefer_param'."
                        )
                    elif conflict == "prefer_param":
                        tz = param_tz
            local_date = v.date()
            local_date = datetime.combine(local_date, time.min).replace(tzinfo=tz)
            return local_date.astimezone(gettz("UTC")).date()

        # 6) naive datetime: must be interpreted
        if exchange_code is None and tzinfo is None:
            if strict_naive:
                raise ValueError(
                    "Naive datetime requires exchange_code or tzinfo to interpret. "
                    "Or set strict_naive=False to treat it as UTC."
                )
            # treat as UTC naive
            return v.date()
        
        tz = self._resolve_tz(exchange_code, tzinfo)
        local_date = v.date()
        local_date = datetime.combine(local_date, time.min).replace(tzinfo=tz)
        return local_date.astimezone(gettz("UTC")).date()


# =================================
# DateTimeConverter: 只管“时间戳语义”
# =================================

@dataclass
class DateTimeConverter:
    """
    只负责 datetime（时间点）相关转换：
    - 输入可以是 datetime / date / str / timestamp / None
    - 输出建议统一为 UTC naive datetime（tzinfo=None）
    """

    value: DateTimeLike

    # --------- helpers ---------

    def _resolve_tz(self, exchange_code: Optional[str], tzinfo: Optional[str]):
        """
        用于解释 naive datetime / naive date-only 输入属于哪个时区。
        """
        if exchange_code is not None:
            tz_str = EXCHANGE_TZ.get(exchange_code.upper())
            if not tz_str:
                raise ValueError(f"Unknown exchange_code: {exchange_code}")
        elif tzinfo is not None:
            tz_str = tzinfo
        else:
            tz_str = "UTC"

        tz = gettz(tz_str)
        if tz is None:
            raise ValueError(f"Invalid timezone: {tz_str}")
        return tz

    def _timestamp_to_datetime_utc(self, ts: Union[int, float]) -> datetime:
        """
        支持秒/毫秒/微秒/纳秒时间戳，输出 UTC aware datetime。
        """
        s = str(int(ts))
        if len(s) == 10:       # seconds
            dt = datetime.fromtimestamp(ts, tz=timezone.utc)
        elif len(s) == 13:     # milliseconds
            dt = datetime.fromtimestamp(ts / 1000, tz=timezone.utc)
        elif len(s) == 16:     # microseconds
            dt = datetime.fromtimestamp(ts / 1_000_000, tz=timezone.utc)
        elif len(s) == 19:     # nanoseconds
            dt = datetime.fromtimestamp(ts / 1_000_000_000, tz=timezone.utc)
        else:
            # 兜底：当作秒
            dt = datetime.fromtimestamp(ts, tz=timezone.utc)
        return dt

    def _parse_datetime_string(self, s: str) -> datetime:
        """
        解析字符串为 datetime：
        - 如果是 ISO datetime（含时间），用 isoparse
        - 如果是 YYYY / YYYY-MM / YYYY-MM-DD（date-only），补全为 00:00:00（naive）
        """
        s = s.strip()

        # date-only quick path（与你 DateConverter 规则一致）
        if len(s) == 4 and s.isdigit():                 # YYYY
            d = date(int(s), 1, 1)
            return datetime.combine(d, time.min)
        if len(s) == 7 and s[4] == "-":                 # YYYY-MM
            y, m = map(int, s.split("-"))
            d = date(y, m, 1)
            return datetime.combine(d, time.min)
        if len(s) == 10 and s[4] == "-" and s[7] == "-":  # YYYY-MM-DD
            d = date.fromisoformat(s)
            return datetime.combine(d, time.min)

        # datetime string（可能带 tz）
        return parser.isoparse(s)

    # --------- main API ---------

    def to_utc_datetime_naive(
        self,
        exchange_code: str = None,
        tzinfo: str = None,
        *,
        strict_naive: bool = True,
        conflict: str = "error",  # "error" | "prefer_input" | "prefer_param"
    ) -> datetime:
        """
        统一转换为 UTC naive datetime（tzinfo=None）。

        strict_naive:
        - True:  若输入是 naive datetime 且未提供 exchange_code/tzinfo，则报错（更安全）
        - False: 若未提供解释时区，则默认当作 UTC naive

        conflict:
        - 当输入是 tz-aware datetime，同时又传了 exchange_code/tzinfo：
            "error"        -> 若 tz 不一致则报错
            "prefer_input" -> 以输入 tz 为准（推荐）
            "prefer_param" -> 以参数 tz 为准（不推荐，除非你非常确定）
        """
        v = self.value

        # 1) None -> now UTC
        if v is None:
            return datetime.now(timezone.utc).replace(tzinfo=None)

        # 2) timestamp -> UTC aware -> naive
        if isinstance(v, (int, float)):
            return self._timestamp_to_datetime_utc(v).replace(tzinfo=None)

        # 3) str -> datetime
        if isinstance(v, str):
            v = self._parse_datetime_string(v)

        # 4) date -> treat as local date 00:00:00 (naive)
        if isinstance(v, date) and not isinstance(v, datetime):
            v = datetime.combine(v, time.min)

        if not isinstance(v, datetime):
            raise TypeError(f"Unsupported type: {type(v)}")

        # 5) tz-aware datetime: respect it, but handle conflict if params provided
        if v.tzinfo is not None:
            input_tz = v.tzinfo

            if exchange_code is not None or tzinfo is not None:
                param_tz = self._resolve_tz(exchange_code, tzinfo)
                # tzinfo 对象比较有时不可靠，用 utcoffset 对比更稳一点
                if (v.utcoffset() != v.replace(tzinfo=param_tz).utcoffset()):
                    if conflict == "error":
                        raise ValueError(
                            f"Timezone conflict: input tz={input_tz} vs param tz={param_tz}. "
                            f"Set conflict='prefer_input' or conflict='prefer_param'."
                        )
                    elif conflict == "prefer_param":
                        v = v.replace(tzinfo=param_tz)
                    # prefer_input: do nothing

            return v.astimezone(timezone.utc).replace(tzinfo=None)

        # 6) naive datetime: must be interpreted
        if exchange_code is None and tzinfo is None:
            if strict_naive:
                raise ValueError(
                    "Naive datetime requires exchange_code or tzinfo to interpret. "
                    "Or set strict_naive=False to treat it as UTC."
                )
            # treat as UTC naive
            return v

        tz = self._resolve_tz(exchange_code, tzinfo)
        v_local = v.replace(tzinfo=tz)
        return v_local.astimezone(timezone.utc).replace(tzinfo=None)


# class TimeConverter:
#     def __init__(self, dt=None):
#         if dt is None:
#             self.dt = datetime.now(timezone.utc).replace(tzinfo=None)
#         elif isinstance(dt, str):
#             self.dt = parser.parse(dt)
#         elif isinstance(dt, (int, float)):
#             self.dt = self._timestamp_to_datetime(dt)
#         elif isinstance(dt, datetime):
#             self.dt = dt
#         elif isinstance(dt, date):
#             # 允许直接传 date（用于 date-only 数据）
#             self.dt = dt
#         else:
#             raise TypeError(f"Unsupported dt type: {type(dt)}")

#     def to_datetime(self):
#         return self.dt

#     def add_tz(self, tz_str: str):
#         """给 naive datetime 添加时区（localize 语义：解释为该 tz 的本地时间）"""
#         if isinstance(self.dt, datetime) and self.dt.tzinfo is None:
#             self.dt = self.dt.replace(tzinfo=gettz(tz_str))
#         return self

#     def add_exchange_tz(self, exchange_code: str):
#         """给 naive datetime 添加交易所时区"""
#         tz_str = exchange_timezone_mapping.get(exchange_code)
#         if not tz_str:
#             raise ValueError(f"Unknown exchange_code: {exchange_code}")
#         if isinstance(self.dt, datetime) and self.dt.tzinfo is None:
#             self.dt = self.dt.replace(tzinfo=gettz(tz_str))
#         return self

#     @property
#     def utcize(self):
#         self.dt = self._convert_time("UTC")
#         return self

#     @property
#     def naive(self):
#         if isinstance(self.dt, datetime):
#             self.dt = self.dt.replace(tzinfo=None)
#         return self

#     @property
#     def no_microseconds(self):
#         if not isinstance(self.dt, datetime):
#             raise TypeError("Input must be a datetime object.")
#         self.dt = self.dt.replace(microsecond=0)
#         return self

#     def _convert_time(self, target_tz: str, source_tz: str | None = None):
#         """
#         Convert self.dt (datetime) to target_tz.

#         - If dt is naive and source_tz is None: treat as UTC (legacy behavior)  ← 可用，但要谨慎
#         - If dt is naive and source_tz is provided: localize using source_tz
#         - Then astimezone to target_tz
#         """
#         if not isinstance(self.dt, datetime):
#             raise TypeError("_convert_time expects datetime")

#         if self.dt.tzinfo is None:
#             if source_tz is None:
#                 # 兼容你原先逻辑：naive 默认当 UTC
#                 self.dt = self.dt.replace(tzinfo=gettz("UTC"))
#             else:
#                 self.dt = self.dt.replace(tzinfo=gettz(source_tz))

#         return self.dt.astimezone(gettz(target_tz))

#     # ============================
#     # ✅ NEW: exchange -> utc DATE
#     # ============================
#     def exchange_to_utc_date(self, exchange_code: str) -> date:
#         """
#         Interpret input as an exchange-local DATE, return UTC DATE.

#         Accepts:
#         - date
#         - datetime (naive or aware): only its date part is used as "local date"
#         - str: 'YYYY-MM-DD' or any parseable datetime string; local date is used

#         Rule:
#         local_date @ exchange 00:00 -> convert to UTC -> take .date()
#         """
#         if exchange_code is None:
#             raise ValueError("exchange_code is required")

#         tz_str = exchange_timezone_mapping.get(exchange_code)
#         if not tz_str:
#             raise ValueError(f"Unknown exchange_code: {exchange_code}")
#         tz = gettz(tz_str)

#         # normalize to date
#         if isinstance(self.dt, date) and not isinstance(self.dt, datetime):
#             local_date = self.dt
#         elif isinstance(self.dt, datetime):
#             local_date = self.dt.date()
#         elif isinstance(self.dt, str):
#             local_date = parser.parse(self.dt).date()
#         else:
#             raise TypeError(f"Unsupported type for exchange_to_utc_date: {type(self.dt)}")

#         local_start = datetime.combine(local_date, time.min).replace(tzinfo=tz)
#         utc_dt = local_start.astimezone(gettz("UTC"))
#         return utc_dt.date()

#     # =====================================
#     # ✅ UPDATED: exchange -> utc DATETIME
#     # =====================================
#     def exchange_to_utc_datetime(
#         self,
#         exchange_code: str | None = None,
#         input_tz: str | None = None,
#         conflict: str = "raise",          # "raise" | "trust_dt" | "override"
#         allow_naive_as_utc: bool = False  # 以前你的行为是 True；我建议默认 False 更安全
#     ) -> datetime:
#         """
#         Convert datetime to UTC naive.

#         - tz-aware dt: convert to UTC (naive)
#           - if exchange_code/input_tz provided and conflicts:
#               conflict="raise" -> raise
#               conflict="trust_dt" -> ignore provided tz
#               conflict="override" -> reinterpret wall time in provided tz (rare,危险)

#         - tz-naive dt:
#             - if exchange_code provided: treat as exchange local time
#             - elif input_tz provided: treat as input_tz local time
#             - elif allow_naive_as_utc: treat as UTC
#             - else: raise
#         """
#         if not isinstance(self.dt, datetime):
#             raise TypeError("exchange_to_utc_datetime expects datetime (not date). For date-only use exchange_to_utc_date().")

#         tz_str = None
#         if exchange_code is not None:
#             tz_str = exchange_timezone_mapping.get(exchange_code)
#             if not tz_str:
#                 raise ValueError(f"Unknown exchange_code: {exchange_code}")
#             tz_str = gettz(tz_str)
#         elif input_tz is not None:
#             tz_str = gettz(input_tz)

#         # tz-aware
#         if self.dt.tzinfo is not None:
#             if tz_str is not None:
#                 dt_zone = getattr(self.dt.tzinfo, "tzname", lambda _: None)(self.dt)
#                 p_zone = getattr(tz_str, "tzname", lambda _: None)(self.dt)
#                 differs = (dt_zone is not None and p_zone is not None and dt_zone != p_zone)

#                 if differs and conflict == "raise":
#                     raise ValueError(f"Timezone conflict: dt tz={dt_zone}, provided tz={p_zone}")
#                 if differs and conflict == "override":
#                     # reinterpret "wall time" in provided tz (危险：只在你明确需要覆盖时用)
#                     naive_wall = self.dt.replace(tzinfo=None)
#                     self.dt = naive_wall.replace(tzinfo=tz_str)

#             # trust dt (default) -> UTC naive
#             return self.dt.astimezone(gettz("UTC")).replace(tzinfo=None)

#         # tz-naive
#         if tz_str is not None:
#             local_aware = self.dt.replace(tzinfo=tz_str)
#             return local_aware.astimezone(gettz("UTC")).replace(tzinfo=None)

#         if allow_naive_as_utc:
#             # 兼容你旧逻辑：naive 默认当 UTC
#             return self.dt

#         raise ValueError("Naive datetime requires exchange_code or input_tz (or set allow_naive_as_utc=True).")

#     @staticmethod
#     def _timestamp_to_datetime(timestamp):
#         s = str(int(timestamp))
#         if len(s) == 10:
#             return datetime.fromtimestamp(timestamp, tz=timezone.utc).replace(tzinfo=None)
#         if len(s) == 13:
#             return datetime.fromtimestamp(timestamp / 1000, tz=timezone.utc).replace(tzinfo=None)
#         if len(s) == 16:
#             return datetime.fromtimestamp(timestamp / 1_000_000, tz=timezone.utc).replace(tzinfo=None)
#         if len(s) == 19:
#             return datetime.fromtimestamp(timestamp / 1_000_000_000, tz=timezone.utc).replace(tzinfo=None)
#         raise ValueError(f"Unsupported timestamp precision: {timestamp}")
        

# ----------------------------
# Types
# ----------------------------
DateTimeInput = Union[None, str, datetime, date, int, float]
SrcTz = Literal["auto", "exchange", "local", "utc"]

DateInput = Union[None, str, datetime, date, int, float]
# ============================
# TimeConverter
# ============================
@dataclass(frozen=True)
class TimeConverter:
    """
    核心设计原则：
    - exchange：长期业务语义（交易所时间）
    - src：仅用于“输入解释”，默认 auto（= naive 按 exchange）
    - aware datetime：tzinfo 是事实，src 只能校验，不能覆盖
    """
    exchange: str
    local_tz_name: Optional[str] = None
    exchange_timezone_mapping: Optional[Dict[str, str]] = None

    # -------- init --------
    def __post_init__(self) -> None:
        mapping = self.exchange_timezone_mapping or EXCHANGE_TZ
        if self.exchange not in mapping:
            raise KeyError(f"Unknown exchange: {self.exchange!r}")

        object.__setattr__(self, "_exchange_tz", ZoneInfo(mapping[self.exchange]))

        if self.local_tz_name:
            local_tz = ZoneInfo(self.local_tz_name)
        else:
            local_tz = datetime.now().astimezone().tzinfo or ZoneInfo("UTC")

        object.__setattr__(self, "_local_tz", local_tz)

    # -------- properties --------
    @property
    def exchange_tz(self) -> ZoneInfo:
        return self._exchange_tz  # type: ignore[attr-defined]

    @property
    def local_tz(self):
        return self._local_tz  # type: ignore[attr-defined]
    
    @staticmethod
    def now_utc(naive: bool = True) -> datetime:
        dt = datetime.now(timezone.utc)
        return dt.replace(tzinfo=None) if naive else dt

    # =========================================================
    # Public APIs
    # =========================================================
    def to_exchange(
        self,
        value: DateTimeInput = None,
        *,
        src: SrcTz = "auto",
        naive: bool = True,
    ) -> datetime:
        dt_utc = self._to_utc(value, src)
        out = dt_utc.astimezone(self.exchange_tz)
        return out.replace(tzinfo=None) if naive else out

    def to_local(
        self,
        value: DateTimeInput = None,
        *,
        src: SrcTz = "auto",
        naive: bool = True,
    ) -> datetime:
        dt_utc = self._to_utc(value, src)
        out = dt_utc.astimezone(self.local_tz)
        return out.replace(tzinfo=None) if naive else out

    def to_utc(
        self,
        value: DateTimeInput = None,
        *,
        src: SrcTz = "auto",
        naive: bool = True,
    ) -> datetime:
        out = self._to_utc(value, src)
        return out.replace(tzinfo=None) if naive else out
    
    def to_date(self, value: DateInput = None) -> date:
        """
        极简 to_date：
        - None            -> 今天（本地）
        - date            -> 原样返回
        - datetime        -> value.date()
        - timestamp       -> 本地时间 date
        - str             -> 尽力解析，取 date
        """
        if value is None:
            return datetime.now(gettz("UTC")).date()

        if isinstance(value, date) and not isinstance(value, datetime):
            return value

        if isinstance(value, datetime):
            return value.date()

        if isinstance(value, (int, float)):
            return datetime.fromtimestamp(value).date()

        if isinstance(value, str):
            s = value.strip()

            # ISO / 常见格式
            try:
                return datetime.fromisoformat(s.replace("T", " ")).date()
            except ValueError:
                pass

            for fmt in (
                "%Y-%m-%d",
                "%Y/%m/%d",
                "%Y-%m-%d %H:%M:%S",
                "%Y/%m/%d %H:%M:%S",
                "%Y-%m-%d %H:%M",
                "%Y/%m/%d %H:%M",
            ):
                try:
                    return datetime.strptime(s, fmt).date()
                except ValueError:
                    continue

            raise ValueError(f"Cannot parse date from string: {value!r}")

        raise TypeError(f"Unsupported type: {type(value).__name__}")


    # =========================================================
    # Core logic
    # =========================================================
    def _to_utc(self, value: DateTimeInput, src: SrcTz) -> datetime:
        # None → now (UTC aware)
        if value is None:
            return datetime.now(timezone.utc)

        # timestamp → UTC
        if isinstance(value, (int, float)):
            return datetime.fromtimestamp(float(value), tz=timezone.utc)

        # date → midnight, then treat as naive
        if isinstance(value, date) and not isinstance(value, datetime):
            dt = datetime.combine(value, time(0, 0, 0))
            return self._attach_and_convert(dt, src)

        # datetime
        if isinstance(value, datetime):
            if value.tzinfo is not None:
                self._validate_aware_src(value, src)
                return value.astimezone(timezone.utc)
            return self._attach_and_convert(value, src)

        # string
        if isinstance(value, str):
            dt = self._parse_datetime_string(value)
            if dt.tzinfo is not None:
                self._validate_aware_src(dt, src)
                return dt.astimezone(timezone.utc)
            return self._attach_and_convert(dt, src)

        raise TypeError(f"Unsupported input type: {type(value).__name__}")

    # -------- helpers --------
    def _attach_and_convert(self, naive_dt: datetime, src: SrcTz) -> datetime:
        tz = self._resolve_src_tz(src)
        return naive_dt.replace(tzinfo=tz).astimezone(timezone.utc)

    def _resolve_src_tz(self, src: SrcTz):
        if src == "utc":
            return timezone.utc
        if src == "local":
            return self.local_tz
        if src == "exchange":
            return self.exchange_tz
        # auto：naive 默认按 exchange（交易系统最安全）
        return self.exchange_tz

    def _validate_aware_src(self, dt: datetime, src: SrcTz) -> None:
        """
        aware datetime 的 tzinfo 是事实：
        - src=auto：完全信 tzinfo
        - src!=auto：必须一致，否则报错
        """
        if src == "auto":
            return

        expected = {
            "utc": timezone.utc,
            "exchange": self.exchange_tz,
            "local": self.local_tz,
        }.get(src)

        if expected and dt.tzinfo != expected:
            raise ValueError(
                f"Timezone mismatch: datetime has tz={dt.tzinfo}, "
                f"but src='{src}' expects tz={expected}"
            )

    def _parse_datetime_string(self, s: str) -> datetime:
        s = s.strip()

        # ISO Z
        if s.endswith(("Z", "z")):
            return datetime.fromisoformat(s[:-1] + "+00:00")

        try:
            return datetime.fromisoformat(s.replace("T", " "))
        except ValueError:
            pass

        fmts = [
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%d %H:%M",
            "%Y/%m/%d %H:%M:%S",
            "%Y/%m/%d %H:%M",
            "%Y-%m-%d",
            "%Y/%m/%d",
        ]
        for f in fmts:
            try:
                return datetime.strptime(s, f)
            except ValueError:
                continue

        raise ValueError(f"Unrecognized datetime string: {s!r}")


# 测试代码
if __name__ == "__main__":
    TimeConverterObj = TimeConverter("US")
    print(TimeConverterObj.to_exchange("2024-01-01 09:30:00", src='exchange'))
    print(TimeConverterObj.to_date("2024-01-01 09:30:00"))
    print(TimeConverterObj.to_local("2024-01-01T09:30:00Z"))
    print(TimeConverterObj.to_utc("2024-01-01T09:30:00Z"))  
    # print(DateConverter("2024-01").to_utc_date_naive('AU', conflict='prefer_param'))
    # print(DateTimeConverter(1234567.12334).to_utc_datetime_naive('AU', conflict='prefer_param'))
    # print(DateConverter("2024-01-01T09:30:00.0002Z").to_utc_date_naive('AU', conflict='prefer_param'))
    # print(DateTimeConverter("2024-01-02T09:30:00+11:00").to_utc_datetime_naive('US', 'AU', conflict="prefer_param"))
    # print(DateTimeConverter("2024-01-01T09:30:00.0002Z").to_utc_datetime_naive('US', 'AU', conflict="prefer_param"))
    # print(DateTimeConverter(datetime(1,1,1,1,1,1,1)).to_utc_datetime_naive('US', 'AU', conflict="prefer_param"))
    # print(DateConverter(datetime(2024, 1, 2, 9, 30, tzinfo=gettz("Australia/Sydney"))).to_utc_date_naive('US', 'AU', conflict="prefer_input"))

    # # 示例
    # local_time = TimeConverter.local_now()
    # print(f"Local Time: {local_time}")

    # exchange_code = "NYSE"
    # exchange_time = TimeConverter.exchange_now(exchange_code)
    # print(f"Exchange ({exchange_code}) Time: {exchange_time}")

    # local_to_utc = TimeConverter.local_to_utc_time(local_time)
    # print(f"Local to UTC Time: {local_to_utc}")

    # utc_to_local = TimeConverter.utc_to_local_time(local_to_utc)
    # print(f"UTC to Local Time: {utc_to_local}")
    # exchange_code = "us_stock"

    # exchange_time = "2024-01-01"
    # exchange_to_utc = TimeConverter.exchange_to_utc_time(exchange_code, exchange_time)
    # print(f"Exchange to UTC Time: {TimeConverter.to_string(exchange_to_utc)}")

    # utc_to_exchange = TimeConverter.utc_to_exchange_time(exchange_code, exchange_to_utc)
    # print(f"UTC to Exchange Time: {utc_to_exchange}")