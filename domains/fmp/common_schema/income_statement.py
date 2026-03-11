from sqlalchemy import Column, String, Float, BigInteger, DateTime, Integer

from tiger_api.infra.transition.schema import DateMixin


class IncomeStatement(DateMixin):
    """
    Domain class for storing income statement data.
    """

    reported_currency = Column(String, nullable=True)
    cik = Column(String, nullable=True)
    date = Column(DateTime, nullable=True)
    filling_date = Column(DateTime, nullable=True)
    accepted_date = Column(DateTime, nullable=True)
    calendar_year = Column(Integer, nullable=True)
    period = Column(String, nullable=True)
    revenue = Column(BigInteger, nullable=True)
    cost_of_revenue = Column(BigInteger, nullable=True)
    gross_profit = Column(BigInteger, nullable=True)
    gross_profit_ratio = Column(Float, nullable=True)
    research_and_development_expenses = Column(BigInteger, nullable=True)
    selling_general_and_administrative_expenses = Column(BigInteger, nullable=True)
    operating_expenses = Column(BigInteger, nullable=True)
    operating_income = Column(BigInteger, nullable=True)
    operating_income_ratio = Column(Float, nullable=True)
    net_income = Column(BigInteger, nullable=True)
    net_income_ratio = Column(Float, nullable=True)
    eps = Column(Float, nullable=True)
    eps_diluted = Column(Float, nullable=True)
    weighted_average_shares_out = Column(BigInteger, nullable=True)
    weighted_average_shares_out_dil = Column(BigInteger, nullable=True)
    link = Column(String, nullable=True)
    final_link = Column(String, nullable=True)
    date_updated = Column(DateTime)


