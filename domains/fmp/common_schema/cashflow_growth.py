from sqlalchemy import Column, Float, String, Integer, DateTime

from tiger_api.infra.transition.schema import DateMixin


class CashflowGrowth(DateMixin):
    symbol = Column(String, primary_key=True)
    date = Column(String)
    period = Column(String)
    calendar_year = Column(Integer)

    # Growth metrics
    growth_net_income = Column(Float)
    growth_depreciation_and_amortization = Column(Float)
    growth_stock_based_compensation = Column(Float)
    growth_change_in_working_capital = Column(Float)
    growth_accounts_receivables = Column(Float)
    growth_inventory = Column(Float)
    growth_accounts_payables = Column(Float)
    growth_other_working_capital = Column(Float)
    growth_other_non_cash_items = Column(Float)
    growth_net_cash_provided_by_operating_activities = Column(Float)
    growth_investments_in_property_plant_and_equipment = Column(Float)
    growth_acquisitions_net = Column(Float)
    growth_purchases_of_investments = Column(Float)
    growth_sales_maturities_of_investments = Column(Float)
    growth_net_cash_used_for_investing_activities = Column(Float)
    growth_debt_repayment = Column(Float)
    growth_common_stock_issued = Column(Float)
    growth_common_stock_repurchased = Column(Float)
    growth_deferred_income_tax = Column(Float)
    growth_dividends_paid = Column(Float)
    growth_net_cash_used_provided_by_financing_activities = Column(Float)
    growth_effect_of_forex_changes_on_cash = Column(Float)
    growth_net_change_in_cash = Column(Float)
    growth_cash_at_end_of_period = Column(Float)
    growth_cash_at_beginning_of_period = Column(Float)
    growth_operating_cash_flow = Column(Float)
    growth_capital_expenditure = Column(Float)
    growth_free_cash_flow = Column(Float)
    growth_other_investing_activites = Column(Float)
    growth_other_financing_activites = Column(Float)

    # Timestamps
    updated_at = Column(DateTime)
    created_at = Column(DateTime)

