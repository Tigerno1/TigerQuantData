from sqlalchemy import (
    Column, Integer, BigInteger, String, Text, CHAR, SmallInteger,
    UniqueConstraint, Index
)

from tiger_api.infra.transition.schema import BaseMixin

class SimFinCompany(BaseMixin):

    simfin_id = Column(Integer, primary_key=True)          # SimFinId
    ticker = Column(String(32), nullable=False)            # Ticker
    market = Column(String(16), nullable=False)            # Market

    company_name = Column(String(256), nullable=False)     # Company Name
    industry_id = Column(Integer, nullable=True)           # IndustryId
    isin = Column(String(32), nullable=True)               # ISIN

    fiscal_year_end_month = Column(SmallInteger, nullable=True)  # End of financial year (month) 1-12
    employees = Column(Integer, nullable=True)             # Number Employees
    business_summary = Column(Text, nullable=True)         # Business Summary

    cik = Column(BigInteger, nullable=True)                # CIK
    main_currency = Column(CHAR(3), nullable=True)         # Main Currency (e.g., USD)


