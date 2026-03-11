from typing import Literal, Optional, Union
from datetime import datetime, date
import pandas as pd

Frequency = Literal[
    "static",   # 非时间序列（company / list / metadata）
    "tick",     # tick-level
    "1min",
    "5min",
    "15min",
    "30min",
    "1h",
    "4h",
    "1d",
    "1w",
    "1q",
    "ttm",
    "1y",
]




StartEndType = Optional[Union[str, int, date, datetime]]

ProviderType =  Literal[
    "eod",
    "quickfs",
    "iex",
    "alpha",
    "simfin"
]

countryType = Literal[
    "us",
    "au",
    "hk",
    "cn"                  
]

SecType = Literal[
    "stock",
    "etf"
]

IntervalType = Literal[
    "tick",
    "1min",
    "5min",
    "1d",
    "1w",
    "1m",
    "1q",
    "1y"
]

ReturnType = Literal[
    "df",
    "domain",
    "dict"
]


ExchangeType = Literal[
    "SZ",
    "SH",
    "BJ",
]

BroadIndexType = Literal[
    "SSE",
    "SZSE",
    "ChiNext",
    "STAR",
    "CSI-300",
    "CSI-500",
    "CSI-1000",
    "SSE-50",
]


MarketType = Literal["上证主板", "深证主板", "创业板", "北交所", "科创板", "北交所", "CDR", "新三板"]


class Markets:
    SH_MAIN = "上证主板"
    SZ_MAIN = "深证主板"
    CHI_NEXT = "创业板"
    BSE = "北交所"
    STAR = "科创板"
    CDR = "CDR"


TradeActionType = Literal[
    "开仓",
    "平仓",
    "止损",
    "止盈",
]


class TradeActions:
    OPEN = "开仓"
    CLOSE = "平仓"
    STOP_LOSS = "止损"
    TAKE_PROFIT = "止盈"


IndSeries = pd.Series


class MarketPhase:
    CLOSED = "closed"
    LUNCHBREAK = "lunchbreak"  # 1130 - 1300
    PRE_OPEN = "pre-open"  # 0900 - 0915
    PRE_OPEN_CALL_P1 = "pre-open-call-phase-1"  # 0915 - 0925
    PRE_OPEN_CALL_P2 = "pre-open-call-phase-2"  # 0925 - 0930
    CONT_TRADE = "continuous-trading"  # 0930 - 1130, 1300 - 1453
    CONT_TRADE_PRE_CLOSE = "continuous-trading-pre-close"  # 1453 - 1457
    PRE_CLOSE_CALL = "pre-close-bidding"  # 1457 - 1500


us_exchanges = ['NYSE', 'NASDAQ', 'BATS', 'OTCQB', 'PINK', 'OTCQX', 'OTCMKTS', 'NMFQS', 'NYSE MKT','OTCBB', 'OTCGREY', 'BATS', 'OTC']
exchange_timezones = {
    # 证券交易所
    'PINK': 'America/New_York',
    'NYSE': 'America/New_York',
    'NASDAQ': 'America/New_York',
    'AMEX': 'America/New_York',
    'US': 'America/New_York',
    'NMFQS': 'America/New_York',
    'NYSE ARCA': 'America/New_York',
    'OTCMKTS': 'America/New_York',
    'OTCGREY': 'America/New_York',
    'NYSE MKT': 'America/New_York',
    'OTCBB': 'America/New_York',
    'OTCQX': 'America/New_York',
    'OTCCE': 'America/New_York',
    'OTC': 'America/New_York',
    'OTCQB': 'America/New_York',
    'BATS': 'America/New_York',
    'NASDAQ': 'America/New_York',
    None: 'UTC',
    'LSE': 'Europe/London',
    'JPX': 'Asia/Tokyo',
    'SSE': 'Asia/Shanghai',
    'HKEX': 'Asia/Hong_Kong',
    'FSE': 'Europe/Berlin',
    'TSX': 'America/Toronto',
    'ASX': 'Australia/Sydney',
    'BSE': 'Asia/Kolkata',
    'SGX': 'Asia/Singapore',
    'SIX': 'Europe/Zurich',
    'Borsa Italiana': 'Europe/Rome',
    'BME': 'Europe/Madrid',
    'Euronext Paris': 'Europe/Paris',
    'Euronext Amsterdam': 'Europe/Amsterdam',
    # 期货交易所
    'CME': 'America/Chicago',
    'NYMEX': 'America/New_York',
    'ICE': 'America/New_York',
    'CBOE': 'America/Chicago',
    'TOCOM': 'Asia/Tokyo',
    'DCE': 'Asia/Shanghai',
    'ZCE': 'Asia/Shanghai',
    'SHFE': 'Asia/Shanghai',
    'NCDEX': 'Asia/Kolkata',
    'MCX': 'Asia/Kolkata',
    'EUREX': 'Europe/Berlin',
    'LME': 'Europe/London',
    'SGX': 'Asia/Singapore',
    'HKEX': 'Asia/Hong_Kong',
    # 期权交易所
    'CBOE': 'America/Chicago',
    'NASDAQ OMX': 'America/New_York',
    'NYSE American Options': 'America/New_York',
    'ICE Futures U.S.': 'America/New_York',
    # 'Eurex': 'Europe/Berlin',
    # 'JPX - OSE': 'Asia/Tokyo',
    # 'KRX': 'Asia/Seoul',
    # 'HKEX': 'Asia/Hong_Kong',
    # 'SGX': 'Asia/Singapore',
    # 'ASX': 'Australia/Sydney',
    # 'BSE': 'Asia/Kolkata',
    # 'SSE': 'Asia/Shanghai',
    # 基金和 ETF 交易所
    'NYSE Arca': 'America/New_York',
    # 'NASDAQ': 'America/New_York',
    # 'LSE': 'Europe/London',
    # 'JPX': 'Asia/Tokyo',
    'SZSE': 'Asia/Shanghai',
    # 'Euronext Paris': 'Europe/Paris',
    # 'Euronext Amsterdam': 'Europe/Amsterdam'
}

