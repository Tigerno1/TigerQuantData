from sqlalchemy import Column, String, Float, Integer, DateTime
from sqlalchemy.orm import declarative_base

from tiger_api.infra.transition.schema import DateMixin
from tiger_api.infra.transition.db_manager import DBManager 
Base = declarative_base()

class IndexPrice(DateMixin):
    date = Column(DateTime)
    open = Column(Float)
    high = Column(Float)
    low = Column(Float)
    close = Column(Float)
    volume = Column(Integer)

class YahooUSIndex1DSP500(IndexPrice, Base):
    __tablename__ = "yahoo_us_index_1d_sp500"


DBManager.register_schema("yahoo", "us", "list", Base)