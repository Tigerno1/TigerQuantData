from sqlalchemy import Column, String, Float

from tiger_api.infra.transition.schema import DateMixin 


class FinancialGrowth(DateMixin):
    """
    Domain class for storing financial growth metrics.
    """

    period = Column(String, nullable=False)

    # Growth metrics
    revenue_growth = Column(Float, nullable=True)
    gross_profit_growth = Column(Float, nullable=True)
    ebit_growth = Column(Float, nullable=True)
    operating_income_growth = Column(Float, nullable=True)
    net_income_growth = Column(Float, nullable=True)
    eps_growth = Column(Float, nullable=True)
    eps_diluted_growth = Column(Float, nullable=True)
    weighted_average_shares_growth = Column(Float, nullable=True)
    weighted_average_shares_diluted_growth = Column(Float, nullable=True)
    dividends_per_share_growth = Column(Float, nullable=True)
    operating_cash_flow_growth = Column(Float, nullable=True)
    free_cash_flow_growth = Column(Float, nullable=True)

    # Multi-year growth metrics
    ten_y_revenue_growth_per_share = Column(Float, nullable=True)
    five_y_revenue_growth_per_share = Column(Float, nullable=True)
    three_y_revenue_growth_per_share = Column(Float, nullable=True)
    ten_y_operating_cf_growth_per_share = Column(Float, nullable=True)
    five_y_operating_cf_growth_per_share = Column(Float, nullable=True)
    three_y_operating_cf_growth_per_share = Column(Float, nullable=True)
    ten_y_net_income_growth_per_share = Column(Float, nullable=True)
    five_y_net_income_growth_per_share = Column(Float, nullable=True)
    three_y_net_income_growth_per_share = Column(Float, nullable=True)
    ten_y_shareholders_equity_growth_per_share = Column(Float, nullable=True)
    five_y_shareholders_equity_growth_per_share = Column(Float, nullable=True)
    three_y_shareholders_equity_growth_per_share = Column(Float, nullable=True)
    ten_y_dividend_per_share_growth_per_share = Column(Float, nullable=True)
    five_y_dividend_per_share_growth_per_share = Column(Float, nullable=True)
    three_y_dividend_per_share_growth_per_share = Column(Float, nullable=True)

    # Additional growth metrics
    receivables_growth = Column(Float, nullable=True)
    inventory_growth = Column(Float, nullable=True)
    asset_growth = Column(Float, nullable=True)
    book_value_per_share_growth = Column(Float, nullable=True)
    debt_growth = Column(Float, nullable=True)
    rd_expense_growth = Column(Float, nullable=True)
    sga_expenses_growth = Column(Float, nullable=True)

