from sqlalchemy import Column, String, Boolean,Text, Integer, JSON, Float

from tiger_api.infra.transition.schema import DateMixin 


class Highlights(DateMixin):
    market_capitalization = Column(Float)
    market_capitalization_mln = Column(Float)
    ebitda = Column(Float)
    pe_ratio = Column(Float)
    peg_ratio = Column(Float)
    wall_street_target_price = Column(Float)
    book_value = Column(Float)
    dividend_share = Column(Float)
    dividend_yield = Column(Float)
    earnings_share = Column(Float)
    eps_estimate_current_year = Column(Float)
    eps_estimate_next_year = Column(Float)
    eps_estimate_next_quarter = Column(Float)
    eps_estimate_current_quarter = Column(Float)
    most_recent_quarter = Column(String(32))
    profit_margin = Column(Float)
    operating_margin_ttm = Column(Float)
    return_on_assets_ttm = Column(Float)
    return_on_equity_ttm = Column(Float)
    revenue_ttm = Column(Float)
    revenue_per_share_ttm = Column(Float)
    quarterly_revenue_growth_yoy = Column(Float)
    gross_profit_ttm = Column(Float)
    diluted_eps_ttm = Column(Float)
    quarterly_earnings_growth_yoy = Column(Float)



