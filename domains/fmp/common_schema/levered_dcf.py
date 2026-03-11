from sqlalchemy import Column, String, Float
from tiger_api.infra.transition.schema import DateMixin


class LeveredDCF(DateMixin):
    """
    Domain class for storing financial projections and valuations.
    """

    year = Column(String)
    revenue = Column(Float)
    revenue_percentage = Column(Float)
    capital_expenditure = Column(Float)
    capital_expenditure_percentage = Column(Float)
    price = Column(Float)
    beta = Column(Float)
    diluted_shares_outstanding = Column(Float)
    cost_of_debt = Column(Float)
    tax_rate = Column(Float)
    after_tax_cost_of_debt = Column(Float)
    risk_free_rate = Column(Float)
    market_risk_premium = Column(Float)
    cost_of_equity = Column(Float)
    total_debt = Column(Float)
    total_equity = Column(Float)
    total_capital = Column(Float)
    debt_weighting = Column(Float)
    equity_weighting = Column(Float)
    wacc = Column(Float)
    operating_cash_flow = Column(Float)
    pv_lfcf = Column(Float)
    sum_pv_lfcf = Column(Float)
    long_term_growth_rate = Column(Float)
    free_cash_flow = Column(Float)
    terminal_value = Column(Float)
    present_terminal_value = Column(Float)
    enterprise_value = Column(Float)
    net_debt = Column(Float)
    equity_value = Column(Float)
    equity_value_per_share = Column(Float)
    free_cash_flow_t1 = Column(Float)
    operating_cash_flow_percentage = Column(Float)

