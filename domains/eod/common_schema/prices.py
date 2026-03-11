from sqlalchemy import Column, String, Float, Integer, DateTime, Index, BigInteger

from tiger_api.infra.transition.schema import DateMixin



class EODPrice(DateMixin):
    date = Column(String(32))
    open = Column(Float, nullable=False)
    high = Column(Float, nullable=False)
    low = Column(Float, nullable=False)
    close = Column(Float, nullable=False)
    adjusted_close = Column(Float, nullable=False)
    volume = Column(Integer, nullable=False)
    # symbol = Column(String(length=32), nullable=False, index=True)

class RealTimePrice(DateMixin):
    timestamp = Column(BigInteger)
    gmtoffset = Column(Integer)
    open = Column(Float)
    high = Column(Float)
    low = Column(Float)
    close = Column(Float)
    volume = Column(Integer)
    previous_close = Column(Float)
    change = Column(Float)
    change_p = Column(Float)

class IntradayPrice(DateMixin): 
    datetime = Column(String(32))
    timestamp = Column(BigInteger)
    gmtoffset = Column(Integer)
    open = Column(Float)
    high = Column(Float)
    low = Column(Float)
    close = Column(Float)
    volume = Column(Integer)

class TickPrice(DateMixin):
    id = Column(String, primary_key=True)  # 可用 symbol+timestamp 组合
    symbol = Column(String(16), index=True)
    price = Column(Float)
    quantity = Column(Float)
    change_percent = Column(Float)  # 涨跌幅 %
    change_dollar = Column(Float)   # 涨跌额 $
    timestamp = Column(BigInteger, index=True)
    datetime_str = Column(String(32))  # 可选：转为可读时间保存

