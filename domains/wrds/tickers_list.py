from sqlalchemy import Column, Float, JSON, Integer, String, Date
from sqlalchemy.orm import declarative_base

from tiger_api.infra.transition.schema import StartEndMixin
from tiger_api.infra.transition.db_manager import DBManager

# 公共字段 Mixin
class Security(StartEndMixin):
    permno = Column(Integer, nullable=False, comment="Permanent Number")
    start_date = Column(String, nullable=True, comment="namedt: Company name start date")
    end_date = Column(String, nullable=True, comment="nameenddt: Company name end date")
    share_type_code = Column(Integer, nullable=True, comment="shrcd: Share type code")
    exchange_code = Column(Integer, nullable=True, comment="exchcd: Exchange code")
    sic_code = Column(Integer, nullable=True, comment="siccd: Standard Industrial Classification code")
    normalized_cusip = Column(String(12), nullable=True, comment="ncusip: Normalized CUSIP")
    company_name = Column(String(100), nullable=True, comment="comnam: Company name")
    share_class = Column(String(10), nullable=True, comment="shrcls: Share class")
    permco = Column(Integer, nullable=True, comment="permco: Permanent company identifier")
    historical_exchange_code = Column(Integer, nullable=True, comment="hexcd: Historical exchange code")
    cusip = Column(String(12), nullable=True, comment="cusip: CUSIP")
    record_start_date = Column(String, nullable=True, comment="st_date: Record start date")
    record_end_date = Column(String, nullable=True, comment="end_date: Record end date")
    name_change_dummy = Column(Integer, nullable=True, comment="namedum: Dummy variable for name change")



Base = declarative_base() 
class WRDSUSStockBasics(Security, Base):
    __tablename__ = "wrds_us_stock_basics"

DBManager.register_schema("wrds", "us", "stock", Base)

