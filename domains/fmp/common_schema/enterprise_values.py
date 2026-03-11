from sqlalchemy import Column, String, Float, BigInteger

from tiger_api.infra.transition.schema import DateMixin

class EnterpriseValue(DateMixin):
    """
    Domain class for storing enterprise value-related metrics.
    """
    __tablename__ = "enterprise_value_metrics"

    stock_price = Column(Float, nullable=True)
    number_of_shares = Column(BigInteger, nullable=True)
    market_capitalization = Column(BigInteger, nullable=True)
    minus_cash_and_cash_equivalents = Column(BigInteger, nullable=True)
    add_total_debt = Column(BigInteger, nullable=True)
    enterprise_value = Column(BigInteger, nullable=True)

