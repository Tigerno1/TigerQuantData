from sqlalchemy import Column, Float, Integer

from tiger_api.infra.transition.schema import DateMixin


class AnalystRatings(DateMixin):
    rating = Column(Float)
    target_price = Column(Float)
    strong_buy = Column(Integer)
    buy = Column(Integer)
    hold = Column(Integer)
    sell = Column(Integer)
    strong_sell = Column(Integer)

