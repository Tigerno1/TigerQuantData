from sqlalchemy import Column, Float, JSON, Integer, String, Text

from tiger_api.infra.transition.schema import DateMixin 


class InsiderTransactions(DateMixin):
    date = Column(String)
    owner_cik = Column(String, nullable=True)
    owner_name = Column(String)
    transaction_date = Column(String)
    transaction_code = Column(String)
    transaction_amount = Column(Float)
    transaction_price = Column(Float)
    transaction_acquired_disposed = Column(String)
    post_transaction_amount = Column(Float, nullable=True)
    sec_link = Column(String)


