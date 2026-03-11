from sqlalchemy import Column, Float, JSON, Integer, String

from tiger_api.infra.transition.schema import DateMixin


class OutstandingShares(DateMixin):
    date = Column(String)
    date_formatted = Column(String)
    shares_mln = Column(Float)
    shares = Column(Integer)

