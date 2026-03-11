from sqlalchemy import Column, Float

from tiger_api.infra.transition.schema import DateMixin


class Valuation(DateMixin):
    trailing_pe = Column(Float)
    forward_pe = Column(Float)
    price_sales_ttm = Column(Float)
    price_book_mrq = Column(Float)
    enterprise_value = Column(Float)
    enterprise_value_revenue = Column(Float)
    enterprise_value_ebitda = Column(Float)

