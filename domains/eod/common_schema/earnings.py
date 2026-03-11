from sqlalchemy import Column, Float, JSON, Integer, String, Text, DateTime

from tiger_api.infra.transition.schema import DateMixin

class HistoryEarnings(DateMixin):
    report_date = Column(String(length=32))
    date = Column(String(length=32))
    before_after_market = Column(String)
    currency = Column(String)
    eps_actual = Column(Float, nullable=True)
    eps_estimate = Column(Float, nullable=True)
    eps_difference = Column(Float, nullable=True)
    surprise_percent = Column(Float, nullable=True)
   
class TrendEarnings(DateMixin):
    date = Column(String(length=32))
    period = Column(String)
    growth = Column(Float)
    earnings_estimate_avg = Column(Float)
    earnings_estimate_low = Column(Float)
    earnings_estimate_high = Column(Float)
    earnings_estimate_year_ago_eps = Column(Float, nullable=True)
    earnings_estimate_number_of_analysts = Column(Float)
    earnings_estimate_growth = Column(Float)
    revenue_estimate_avg = Column(Float)
    revenue_estimate_low = Column(Float)
    revenue_estimate_high = Column(Float)
    revenue_estimate_year_ago_eps = Column(Float, nullable=True)
    revenue_estimate_number_of_analysts = Column(Float)
    revenue_estimate_growth = Column(Float)
    eps_trend_current = Column(Float)
    eps_trend_7_days_ago = Column(Float)
    eps_trend_30_days_ago = Column(Float)
    eps_trend_60_days_ago = Column(Float)
    eps_trend_90_days_ago = Column(Float)
    eps_revisions_up_last_7_days = Column(Float, nullable=True)
    eps_revisions_up_last_30_days = Column(Float, nullable=True)
    eps_revisions_down_last_7_days = Column(Float, nullable=True)
    eps_revisions_down_last_30_days = Column(Float, nullable=True)


class AnnualEarnings(DateMixin):
    date = Column(String(length=32))
    ep_actual = Column(Float)

