from tiger_api.domains.eod.us.stock.base import Base 

from tiger_api.domains.eod.common_schema.prices import EODPrice, RealTimePrice, IntradayPrice, TickPrice
from tiger_api.infra.registry.table_registry import DatasetMeta

# ----------------------------
# Prices
# ----------------------------

class EODUSStock1DEODPrice(EODPrice, Base):
    __tablename__ = "eod_us_stock_1d_price"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "price", "transition")


class EODUSStock1MinRealTime(RealTimePrice, Base):
    __tablename__ = "eod_us_stock_1min_real_time"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1min", "real_time", "transition")


class EODUSStock1MinIntraday(IntradayPrice, Base):
    __tablename__ = "eod_us_stock_1min_intraday"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1min", "intraday", "transition")


class EODUSStock5MinIntraday(IntradayPrice, Base):
    __tablename__ = "eod_us_stock_5min_intraday"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "5min", "intraday", "transition")


class EODUSStock1HIntraday(IntradayPrice, Base):
    __tablename__ = "eod_us_stock_1h_intraday"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1h", "intraday", "transition")


class EODUSStockTickPrice(TickPrice, Base):
    __tablename__ = "eod_us_stock_tick_price"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "tick", "tick", "transition")
