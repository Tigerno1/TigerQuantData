from sqlalchemy import Column, String, Float, Date

from tiger_api.infra.transition.schema import DateMixin


class DiscountedCashFlow(DateMixin):
    """
    Domain class for storing Discounted Cash Flow (DCF) and stock price data.
    """
    date = Column(String, nullable=False)
    dcf = Column(Float, nullable=False)
    stock_price = Column(Float, nullable=False)

