from sqlalchemy import Column, Float, Integer, String

from tiger_api.infra.transition.schema import DateMixin, BaseMixin


class SplitsDividends(DateMixin):
    forward_annual_dividend_rate = Column(Float)
    forward_annual_dividend_yield = Column(Float)
    payout_ratio = Column(Float)
    dividend_date = Column(String)
    ex_dividend_date = Column(String)
    last_split_factor = Column(String)
    last_split_date = Column(String)
    
class NumberDividendsByYear(BaseMixin):
    year = Column(Integer)
    count = Column(Integer)

