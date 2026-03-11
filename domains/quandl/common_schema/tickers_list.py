from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, String, Integer, Float, Date
from tiger_api.infra.transition.schema import EntityMixin
from tiger_api.infra.transition.db_manager import Cache

# Create a base class for the ORM models
Base = declarative_base()

# Define the Security class with the necessary columns
class Security(EntityMixin):
    symbol = Column(String, nullable=False)
    name = Column(String, nullable=False)
    exchange = Column(String, nullable=False)
    isdelisted = Column(String, nullable=False)
    category = Column(String, nullable=True)
    cusips = Column(String, nullable=True)
    sic_code = Column(String, nullable=True)
    sic_sector = Column(String, nullable=True)
    sic_industry = Column(String, nullable=True)
    fama_sector = Column(String, nullable=True)
    fama_industry = Column(String, nullable=True)
    sector = Column(String, nullable=True)
    industry = Column(String, nullable=True)
    scale_market_capital = Column(String, nullable=True)
    scale_revenue = Column(String, nullable=True)
    related_tickers = Column(String, nullable=True)
    currency = Column(String, nullable=True)
    location = Column(String, nullable=True)
    last_updated = Column(Date, nullable=True)
    first_added = Column(Date, nullable=True)
    first_price_date = Column(Date, nullable=True)
    last_price_date = Column(Date, nullable=True)
    first_quarter = Column(Date, nullable=True)
    last_quarter = Column(Date, nullable=True)
    sec_filings = Column(String, nullable=True)
    company_site = Column(String, nullable=True)

