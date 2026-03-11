from sqlalchemy import (
    Column, Integer, BigInteger, SmallInteger, String, Date, Float, CHAR,
    UniqueConstraint, Index
)
from tiger_api.infra.transition.schema import DateMixin



class SimFinBalanceSheet(DateMixin):

    id = Column(BigInteger, primary_key=True)

    ticker = Column(String(32), nullable=False)
    simfin_id = Column(Integer, nullable=False)
    currency = Column(CHAR(3), nullable=False)

    fiscal_year = Column(SmallInteger, nullable=False)
    fiscal_period = Column(String(8), nullable=False)

    report_date = Column(Date, nullable=True)
    publish_date = Column(Date, nullable=True)
    restated_date = Column(Date, nullable=True)

    shares_basic = Column(Float, nullable=True)
    shares_diluted = Column(Float, nullable=True)

    cash_st_investments = Column(Float, nullable=True)
    interbank_assets = Column(Float, nullable=True)
    st_lt_investments = Column(Float, nullable=True)
    accounts_notes_receivable = Column(Float, nullable=True)
    net_loans = Column(Float, nullable=True)
    net_fixed_assets = Column(Float, nullable=True)
    total_assets = Column(Float, nullable=True)

    total_deposits = Column(Float, nullable=True)
    short_term_debt = Column(Float, nullable=True)
    long_term_debt = Column(Float, nullable=True)
    total_liabilities = Column(Float, nullable=True)

    preferred_equity = Column(Float, nullable=True)
    share_cap_apic = Column(Float, nullable=True)
    treasury_stock = Column(Float, nullable=True)
    retained_earnings = Column(Float, nullable=True)
    total_equity = Column(Float, nullable=True)

    total_liabilities_equity = Column(Float, nullable=True)



class SimFinBalanceSheet(DateMixin):

    ticker = Column(String(32), nullable=False)
    simfin_id = Column(Integer, nullable=False)
    currency = Column(CHAR(3), nullable=False)

    fiscal_year = Column(SmallInteger, nullable=False)
    fiscal_period = Column(String(8), nullable=False)

    report_date = Column(Date, nullable=True)
    publish_date = Column(Date, nullable=True)
    restated_date = Column(Date, nullable=True)

    shares_basic = Column(Float, nullable=True)
    shares_diluted = Column(Float, nullable=True)

    cash_st_investments = Column(Float, nullable=True)
    accounts_notes_receivable = Column(Float, nullable=True)
    inventories = Column(Float, nullable=True)
    total_current_assets = Column(Float, nullable=True)

    ppe_net = Column(Float, nullable=True)
    lt_investments_receivables = Column(Float, nullable=True)
    other_lt_assets = Column(Float, nullable=True)
    total_noncurrent_assets = Column(Float, nullable=True)

    total_assets = Column(Float, nullable=True)

    payables_accruals = Column(Float, nullable=True)
    short_term_debt = Column(Float, nullable=True)
    total_current_liabilities = Column(Float, nullable=True)

    long_term_debt = Column(Float, nullable=True)
    total_noncurrent_liabilities = Column(Float, nullable=True)

    total_liabilities = Column(Float, nullable=True)

    share_cap_apic = Column(Float, nullable=True)
    treasury_stock = Column(Float, nullable=True)
    retained_earnings = Column(Float, nullable=True)
    total_equity = Column(Float, nullable=True)

    total_liabilities_equity = Column(Float, nullable=True)

  

class SimFinBalanceSheetInsurance(DateMixin):
    __tablename__ = "simfin_balance_sheet_insurance"

    id = Column(BigInteger, primary_key=True)

    ticker = Column(String(32), nullable=False)
    simfin_id = Column(Integer, nullable=False)
    currency = Column(CHAR(3), nullable=False)

    fiscal_year = Column(SmallInteger, nullable=False)
    fiscal_period = Column(String(8), nullable=False)

    report_date = Column(Date, nullable=True)
    publish_date = Column(Date, nullable=True)
    restated_date = Column(Date, nullable=True)

    shares_basic = Column(Float, nullable=True)
    shares_diluted = Column(Float, nullable=True)

    total_investments = Column(Float, nullable=True)
    cash_st_investments = Column(Float, nullable=True)
    accounts_notes_receivable = Column(Float, nullable=True)
    ppe_net = Column(Float, nullable=True)
    total_assets = Column(Float, nullable=True)

    insurance_reserves = Column(Float, nullable=True)
    short_term_debt = Column(Float, nullable=True)
    long_term_debt = Column(Float, nullable=True)
    total_liabilities = Column(Float, nullable=True)

    preferred_equity = Column(Float, nullable=True)
    policyholders_equity = Column(Float, nullable=True)
    share_cap_apic = Column(Float, nullable=True)