from sqlalchemy import Column, Float, Integer, JSON

from tiger_api.infra.transition.schema import DateMixin


class Technicals(DateMixin): 
    beta = Column(Float)
    week_high_52 = Column(Float)
    week_low_52	= Column(Float)
    day_ma_50	= Column(Float)
    day_ma_200	= Column(Float)
    Shares_short	= Column(Integer)
    Shares_short_prior_month = Column(Integer)
    short_ratio	= Column(Float)
    short_percent = Column(Float)
