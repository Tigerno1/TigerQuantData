from sqlalchemy import Column, String, Float, BigInteger

from tiger_api.infra.transition.schema import DateMixin


class FinancialScore(DateMixin):
    """
    Domain class for storing financial health metrics like Altman Z-Score and Piotroski Score.
    """

    altman_z_score = Column(Float, nullable=True)
    piotroski_score = Column(Float, nullable=True)
    working_capital = Column(BigInteger, nullable=True)
    total_assets = Column(BigInteger, nullable=True)
    retained_earnings = Column(BigInteger, nullable=True)
    ebit = Column(BigInteger, nullable=True)
    market_cap = Column(BigInteger, nullable=True)
    total_liabilities = Column(BigInteger, nullable=True)
    revenue = Column(BigInteger, nullable=True)

