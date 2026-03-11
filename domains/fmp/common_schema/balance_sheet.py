from sqlalchemy import Column, String, BigInteger, Date, DateTime
 
from tiger_api.infra.transition.schema import DateMixin 

class BalanceSheet(DateMixin):
    """
    Domain class for storing balance sheet data.
    """

    reported_currency = Column(String, nullable=True)
    cik = Column(String, nullable=True)
    date = Column(Date, nullable=True)
    filling_date = Column(Date, nullable=True)
    accepted_date = Column(DateTime, nullable=True)
    calendar_year = Column(BigInteger, nullable=True)
    period = Column(String, nullable=True)

    # Assets
    cash_and_cash_equivalents = Column(BigInteger, nullable=True)
    short_term_investments = Column(BigInteger, nullable=True)
    cash_and_short_term_investments = Column(BigInteger, nullable=True)
    net_receivables = Column(BigInteger, nullable=True)
    inventory = Column(BigInteger, nullable=True)
    other_current_assets = Column(BigInteger, nullable=True)
    total_current_assets = Column(BigInteger, nullable=True)
    property_plant_equipment_net = Column(BigInteger, nullable=True)
    goodwill = Column(BigInteger, nullable=True)
    intangible_assets = Column(BigInteger, nullable=True)
    goodwill_and_intangible_assets = Column(BigInteger, nullable=True)
    long_term_investments = Column(BigInteger, nullable=True)
    tax_assets = Column(BigInteger, nullable=True)
    other_non_current_assets = Column(BigInteger, nullable=True)
    total_non_current_assets = Column(BigInteger, nullable=True)
    other_assets = Column(BigInteger, nullable=True)
    total_assets = Column(BigInteger, nullable=True)

    # Liabilities
    account_payables = Column(BigInteger, nullable=True)
    short_term_debt = Column(BigInteger, nullable=True)
    tax_payables = Column(BigInteger, nullable=True)
    deferred_revenue = Column(BigInteger, nullable=True)
    other_current_liabilities = Column(BigInteger, nullable=True)
    total_current_liabilities = Column(BigInteger, nullable=True)
    long_term_debt = Column(BigInteger, nullable=True)
    deferred_revenue_non_current = Column(BigInteger, nullable=True)
    deferred_tax_liabilities_non_current = Column(BigInteger, nullable=True)
    other_non_current_liabilities = Column(BigInteger, nullable=True)
    total_non_current_liabilities = Column(BigInteger, nullable=True)
    other_liabilities = Column(BigInteger, nullable=True)
    capital_lease_obligations = Column(BigInteger, nullable=True)
    total_liabilities = Column(BigInteger, nullable=True)

    # Equity
    preferred_stock = Column(BigInteger, nullable=True)
    common_stock = Column(BigInteger, nullable=True)
    retained_earnings = Column(BigInteger, nullable=True)
    accumulated_other_comprehensive_income_loss = Column(BigInteger, nullable=True)
    othertotal_stockholders_equity = Column(BigInteger, nullable=True)
    total_stockholders_equity = Column(BigInteger, nullable=True)
    total_equity = Column(BigInteger, nullable=True)
    total_liabilities_and_stockholders_equity = Column(BigInteger, nullable=True)
    minority_interest = Column(BigInteger, nullable=True)
    total_liabilities_and_total_equity = Column(BigInteger, nullable=True)

    # Additional fields
    total_investments = Column(BigInteger, nullable=True)
    total_debt = Column(BigInteger, nullable=True)
    net_debt = Column(BigInteger, nullable=True)

    # Links
    link = Column(String, nullable=True)
    final_link = Column(String, nullable=True)
    
