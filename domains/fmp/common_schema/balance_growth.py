from sqlalchemy import Column, String, Float

from tiger_api.infra.transition.schema import DateMixin


class BalanceSheetGrowth(DateMixin):
    """
    Domain class for storing financial growth balance metrics.
    """

    date = Column(String, nullable=False)
    period = Column(String, nullable=False)
    calendar_year = Column(String, nullable=False)

    # Growth metrics for balance sheet items
    growth_cash_and_cash_equivalents = Column(Float, nullable=True)
    growth_short_term_investments = Column(Float, nullable=True)
    growth_cash_and_short_term_investments = Column(Float, nullable=True)
    growth_net_receivables = Column(Float, nullable=True)
    growth_inventory = Column(Float, nullable=True)
    growth_preferred_stock = Column(Float, nullable=True)
    growth_other_current_assets = Column(Float, nullable=True)
    growth_total_current_assets = Column(Float, nullable=True)
    growth_property_plant_equipment_net = Column(Float, nullable=True)
    growth_goodwill = Column(Float, nullable=True)
    growth_intangible_assets = Column(Float, nullable=True)
    growth_goodwill_and_intangible_assets = Column(Float, nullable=True)
    growth_long_term_investments = Column(Float, nullable=True)
    growth_tax_assets = Column(Float, nullable=True)
    growth_other_non_current_assets = Column(Float, nullable=True)
    growth_total_non_current_assets = Column(Float, nullable=True)
    growth_other_assets = Column(Float, nullable=True)
    growth_total_assets = Column(Float, nullable=True)
    growth_account_payables = Column(Float, nullable=True)
    growth_short_term_debt = Column(Float, nullable=True)
    growth_tax_payables = Column(Float, nullable=True)
    growth_capital_lease_obligations = Column(Float, nullable=True)
    growth_deferred_revenue = Column(Float, nullable=True)
    growth_other_current_liabilities = Column(Float, nullable=True)
    growth_total_current_liabilities = Column(Float, nullable=True)
    growth_long_term_debt = Column(Float, nullable=True)
    growth_deferred_revenue_non_current = Column(Float, nullable=True)
    growth_deferred_tax_liabilities_non_current = Column(Float, nullable=True)
    growth_other_non_current_liabilities = Column(Float, nullable=True)
    growth_total_non_current_liabilities = Column(Float, nullable=True)
    growth_other_liabilities = Column(Float, nullable=True)
    growth_total_liabilities = Column(Float, nullable=True)
    growth_common_stock = Column(Float, nullable=True)
    growth_retained_earnings = Column(Float, nullable=True)
    growth_accumulated_other_comprehensive_income_loss = Column(Float, nullable=True)
    growth_other_total_stockholders_equity = Column(Float, nullable=True)
    growth_total_stockholders_equity = Column(Float, nullable=True)
    growth_total_liabilities_and_stockholders_equity = Column(Float, nullable=True)
    growth_total_investments = Column(Float, nullable=True)
    growth_total_debt = Column(Float, nullable=True)
    growth_net_debt = Column(Float, nullable=True)

    # Metadata
    updated_at = Column(String, nullable=False)
    created_at = Column(String, nullable=False)


