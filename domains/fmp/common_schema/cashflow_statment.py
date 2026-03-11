from sqlalchemy import Column, String, Float, BigInteger
from tiger_api.infra.transition.schema import DateMixin


class CashFlowStatement(DateMixin):
    """
    Domain class for storing cash flow statement data.
    """

    reported_currency = Column(String, nullable=True)
    cik = Column(String, nullable=True)
    date = Column(String, nullable=True)
    filling_date = Column(String, nullable=True)
    accepted_date = Column(String, nullable=True)
    calendar_year = Column(BigInteger, nullable=True)
    period = Column(String, nullable=True)

    # Cash Flow Details
    net_income = Column(BigInteger, nullable=True)
    depreciation_and_amortization = Column(BigInteger, nullable=True)
    deferred_income_tax = Column(BigInteger, nullable=True)
    stock_based_compensation = Column(BigInteger, nullable=True)
    change_in_working_capital = Column(BigInteger, nullable=True)
    accounts_receivables = Column(BigInteger, nullable=True)
    inventory = Column(BigInteger, nullable=True)
    accounts_payables = Column(BigInteger, nullable=True)
    other_working_capital = Column(BigInteger, nullable=True)
    other_non_cash_items = Column(BigInteger, nullable=True)
    net_cash_provided_by_operating_activities = Column(BigInteger, nullable=True)
    investments_in_property_plant_and_equipment = Column(BigInteger, nullable=True)
    acquisitions_net = Column(BigInteger, nullable=True)
    purchases_of_investments = Column(BigInteger, nullable=True)
    sales_maturities_of_investments = Column(BigInteger, nullable=True)
    other_investing_activities = Column(BigInteger, nullable=True)
    net_cash_used_for_investing_activities = Column(BigInteger, nullable=True)
    debt_repayment = Column(BigInteger, nullable=True)
    common_stock_issued = Column(BigInteger, nullable=True)
    common_stock_repurchased = Column(BigInteger, nullable=True)
    dividends_paid = Column(BigInteger, nullable=True)
    other_financing_activities = Column(BigInteger, nullable=True)
    net_cash_used_provided_by_financing_activities = Column(BigInteger, nullable=True)
    effect_of_forex_changes_on_cash = Column(BigInteger, nullable=True)
    net_change_in_cash = Column(BigInteger, nullable=True)
    cash_at_end_of_period = Column(BigInteger, nullable=True)
    cash_at_beginning_of_period = Column(BigInteger, nullable=True)
    operating_cash_flow = Column(BigInteger, nullable=True)
    capital_expenditure = Column(BigInteger, nullable=True)
    free_cash_flow = Column(BigInteger, nullable=True)

    # Links
    link = Column(String, nullable=True)
    final_link = Column(String, nullable=True)
 

