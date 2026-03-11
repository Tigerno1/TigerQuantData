from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

from tiger_api.infra.transition.db_manager import DBManager
from tiger_api.infra.transition.schema import EntityMixin

Base = declarative_base()

class EDGARUSStockCodes(EntityMixin, Base):
    __tablename__ = 'edgar_us_stock_codes'

    cik_str = Column(Integer, nullable=False)
    code = Column(String, nullable=False)
    title = Column(String, nullable=False)


DBManager.register_Schema("edgar", "us", "stock", Base)