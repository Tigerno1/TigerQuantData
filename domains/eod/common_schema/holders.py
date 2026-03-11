from sqlalchemy import Column, String, Boolean,Text, Integer, JSON, Float

from tiger_api.infra.transition.schema import DateMixin


class InstitutionsHolders(DateMixin):
    name = Column(String)
    date = Column(String)
    total_shares = Column(Float)
    total_assets = Column(Float)
    current_shares = Column(Float)
    change = Column(Float)
    change_percentage = Column(Float)

class FundsHolders(DateMixin):
    name = Column(String)
    date = Column(String)
    total_shares = Column(Float)
    total_assets = Column(Float)
    current_shares = Column(Float)
    change = Column(Float)
    change_percentage = Column(Float)

