from sqlalchemy import Column, Float, Integer

from tiger_api.infra.transition.schema import DateMixin


class ShareStats(DateMixin):
    shares_outstanding = Column(Float)
    shares_float = Column(Float)
    percent_insiders = Column(Float)
    percent_institutions = Column(Float)
    shares_short = Column(Float, nullable=True)
    shares_short_prior_month = Column(Float, nullable=True)
    short_ratio = Column(Float, nullable=True)
    short_percent_outstanding = Column(Float, nullable=True)
    short_percent_float = Column(Float, nullable=True)

