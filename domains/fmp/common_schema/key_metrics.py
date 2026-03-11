from sqlalchemy import Column, String, Float, BigInteger
from tiger_api.infra.transition.db_manager import DBManager 
from tiger_api.infra.transition.schema import DateMixin


class KeyMetrics(DateMixin):
    """
    Domain class for storing financial ratios and metrics.
    """
    date = Column(String, nullable=True)
    calendar_year = Column(BigInteger, nullable=True)
    period = Column(String, nullable=True)

    # Per Share Metrics
    revenue_per_share = Column(Float, nullable=True)
    net_income_per_share = Column(Float, nullable=True)
    operating_cash_flow_per_share = Column(Float, nullable=True)
    free_cash_flow_per_share = Column(Float, nullable=True)
    cash_per_share = Column(Float, nullable=True)
    book_value_per_share = Column(Float, nullable=True)
    tangible_book_value_per_share = Column(Float, nullable=True)
    shareholders_equity_per_share = Column(Float, nullable=True)
    interest_debt_per_share = Column(Float, nullable=True)

    # Valuation Metrics
    market_cap = Column(BigInteger, nullable=True)
    enterprise_value = Column(BigInteger, nullable=True)
    pe_ratio = Column(Float, nullable=True)
    price_to_sales_ratio = Column(Float, nullable=True)
    pocf_ratio = Column(Float, nullable=True)
    pfcf_ratio = Column(Float, nullable=True)
    pb_ratio = Column(Float, nullable=True)
    ptb_ratio = Column(Float, nullable=True)
    ev_to_sales = Column(Float, nullable=True)
    enterprise_value_over_ebitda = Column(Float, nullable=True)
    ev_to_operating_cash_flow = Column(Float, nullable=True)
    ev_to_free_cash_flow = Column(Float, nullable=True)
    earnings_yield = Column(Float, nullable=True)
    free_cash_flow_yield = Column(Float, nullable=True)

    # Leverage Ratios
    debt_to_equity = Column(Float, nullable=True)
    debt_to_assets = Column(Float, nullable=True)
    net_debt_to_ebitda = Column(Float, nullable=True)

    # Liquidity Ratios
    current_ratio = Column(Float, nullable=True)
    interest_coverage = Column(Float, nullable=True)

    # Efficiency Ratios
    income_quality = Column(Float, nullable=True)
    dividend_yield = Column(Float, nullable=True)
    payout_ratio = Column(Float, nullable=True)
    sales_general_and_administrative_to_revenue = Column(Float, nullable=True)
    research_and_development_to_revenue = Column(Float, nullable=True)

    # Other Ratios
    intangibles_to_total_assets = Column(Float, nullable=True)
    capex_to_operating_cash_flow = Column(Float, nullable=True)
    capex_to_revenue = Column(Float, nullable=True)
    capex_to_depreciation = Column(Float, nullable=True)
    stock_based_compensation_to_revenue = Column(Float, nullable=True)
    graham_number = Column(Float, nullable=True)
    roic = Column(Float, nullable=True)
    return_on_tangible_assets = Column(Float, nullable=True)
    graham_net_net = Column(Float, nullable=True)
    working_capital = Column(BigInteger, nullable=True)
    tangible_asset_value = Column(BigInteger, nullable=True)
    net_current_asset_value = Column(BigInteger, nullable=True)
    invested_capital = Column(Float, nullable=True)

    # Operational Metrics
    average_receivables = Column(BigInteger, nullable=True)
    average_payables = Column(BigInteger, nullable=True)
    average_inventory = Column(BigInteger, nullable=True)
    days_sales_outstanding = Column(Float, nullable=True)
    days_payables_outstanding = Column(Float, nullable=True)
    days_of_inventory_on_hand = Column(Float, nullable=True)
    receivables_turnover = Column(Float, nullable=True)
    payables_turnover = Column(Float, nullable=True)
    inventory_turnover = Column(Float, nullable=True)

    # Profitability Metrics
    roe = Column(Float, nullable=True)
    capex_per_share = Column(Float, nullable=True)

