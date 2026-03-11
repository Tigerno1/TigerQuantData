from sqlalchemy import Column, String, Float
from tiger_api.infra.transition.schema import DateMixin


class Ratios(DateMixin):
    """
    Domain class for storing financial performance metrics.
    """

    date = Column(String, nullable=False)
    calendar_year = Column(String, nullable=False)
    period = Column(String, nullable=False)

    # Liquidity Ratios
    current_ratio = Column(Float, nullable=True)
    quick_ratio = Column(Float, nullable=True)
    cash_ratio = Column(Float, nullable=True)

    # Efficiency Ratios
    days_of_sales_outstanding = Column(Float, nullable=True)
    days_of_inventory_outstanding = Column(Float, nullable=True)
    operating_cycle = Column(Float, nullable=True)
    days_of_payables_outstanding = Column(Float, nullable=True)
    cash_conversion_cycle = Column(Float, nullable=True)

    # Profitability Margins
    gross_profit_margin = Column(Float, nullable=True)
    operating_profit_margin = Column(Float, nullable=True)
    pretax_profit_margin = Column(Float, nullable=True)
    net_profit_margin = Column(Float, nullable=True)
    effective_tax_rate = Column(Float, nullable=True)

    # Return Ratios
    return_on_assets = Column(Float, nullable=True)
    return_on_equity = Column(Float, nullable=True)
    return_on_capital_employed = Column(Float, nullable=True)
    net_income_per_ebt = Column(Float, nullable=True)
    ebt_per_ebit = Column(Float, nullable=True)
    ebit_per_revenue = Column(Float, nullable=True)

    # Leverage Ratios
    debt_ratio = Column(Float, nullable=True)
    debt_equity_ratio = Column(Float, nullable=True)
    long_term_debt_to_capitalization = Column(Float, nullable=True)
    total_debt_to_capitalization = Column(Float, nullable=True)
    interest_coverage = Column(Float, nullable=True)
    cash_flow_to_debt_ratio = Column(Float, nullable=True)
    company_equity_multiplier = Column(Float, nullable=True)

    # Turnover Ratios
    receivables_turnover = Column(Float, nullable=True)
    payables_turnover = Column(Float, nullable=True)
    inventory_turnover = Column(Float, nullable=True)
    fixed_asset_turnover = Column(Float, nullable=True)
    asset_turnover = Column(Float, nullable=True)

    # Cash Flow Metrics
    operating_cash_flow_per_share = Column(Float, nullable=True)
    free_cash_flow_per_share = Column(Float, nullable=True)
    cash_per_share = Column(Float, nullable=True)

    # Dividend Ratios
    payout_ratio = Column(Float, nullable=True)
    dividend_payout_ratio = Column(Float, nullable=True)
    dividend_yield = Column(Float, nullable=True)

    # Coverage Ratios
    operating_cash_flow_sales_ratio = Column(Float, nullable=True)
    free_cash_flow_operating_cash_flow_ratio = Column(Float, nullable=True)
    cash_flow_coverage_ratios = Column(Float, nullable=True)
    short_term_coverage_ratios = Column(Float, nullable=True)
    capital_expenditure_coverage_ratio = Column(Float, nullable=True)
    dividend_paid_and_capex_coverage_ratio = Column(Float, nullable=True)

    # Valuation Ratios
    price_book_value_ratio = Column(Float, nullable=True)
    price_to_book_ratio = Column(Float, nullable=True)
    price_to_sales_ratio = Column(Float, nullable=True)
    price_earnings_ratio = Column(Float, nullable=True)
    price_to_free_cash_flows_ratio = Column(Float, nullable=True)
    price_to_operating_cash_flows_ratio = Column(Float, nullable=True)
    price_cash_flow_ratio = Column(Float, nullable=True)
    price_earnings_to_growth_ratio = Column(Float, nullable=True)
    price_sales_ratio = Column(Float, nullable=True)
    enterprise_value_multiple = Column(Float, nullable=True)
    price_fair_value = Column(Float, nullable=True)


