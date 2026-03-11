from sqlalchemy import Column, Float


class RatiosTTM:

    # Dividend-related metrics
    dividend_yield_ttm = Column(Float)
    dividend_yield_percentage_ttm = Column(Float)
    dividend_per_share_ttm = Column(Float)

    # Price/Earnings-related ratios
    pe_ratio_ttm = Column(Float)
    peg_ratio_ttm = Column(Float)
    price_book_value_ratio_ttm = Column(Float)
    price_to_book_ratio_ttm = Column(Float)
    price_to_sales_ratio_ttm = Column(Float)
    price_earnings_ratio_ttm = Column(Float)
    price_to_free_cash_flows_ratio_ttm = Column(Float)
    price_to_operating_cash_flows_ratio_ttm = Column(Float)
    price_cash_flow_ratio_ttm = Column(Float)
    price_earnings_to_growth_ratio_ttm = Column(Float)
    price_sales_ratio_ttm = Column(Float)
    price_fair_value_ttm = Column(Float)

    # Profitability ratios
    payout_ratio_ttm = Column(Float)
    gross_profit_margin_ttm = Column(Float)
    operating_profit_margin_ttm = Column(Float)
    pretax_profit_margin_ttm = Column(Float)
    net_profit_margin_ttm = Column(Float)
    return_on_assets_ttm = Column(Float)
    return_on_equity_ttm = Column(Float)
    return_on_capital_employed_ttm = Column(Float)

    # Taxation
    effective_tax_rate_ttm = Column(Float)
    net_income_per_ebt_ttm = Column(Float)
    ebt_per_ebit_ttm = Column(Float)
    ebit_per_revenue_ttm = Column(Float)

    # Liquidity ratios
    current_ratio_ttm = Column(Float)
    quick_ratio_ttm = Column(Float)
    cash_ratio_ttm = Column(Float)

    # Cash flow ratios
    operating_cash_flow_per_share_ttm = Column(Float)
    free_cash_flow_per_share_ttm = Column(Float)
    cash_per_share_ttm = Column(Float)
    operating_cash_flow_sales_ratio_ttm = Column(Float)
    free_cash_flow_operating_cash_flow_ratio_ttm = Column(Float)
    cash_flow_coverage_ratios_ttm = Column(Float)
    short_term_coverage_ratios_ttm = Column(Float)
    capital_expenditure_coverage_ratio_ttm = Column(Float)
    dividend_paid_and_capex_coverage_ratio_ttm = Column(Float)

    # Debt-related ratios
    debt_ratio_ttm = Column(Float)
    debt_equity_ratio_ttm = Column(Float)
    long_term_debt_to_capitalization_ttm = Column(Float)
    total_debt_to_capitalization_ttm = Column(Float)
    interest_coverage_ttm = Column(Float)
    cash_flow_to_debt_ratio_ttm = Column(Float)

    # Efficiency ratios
    days_of_sales_outstanding_ttm = Column(Float)
    days_of_inventory_outstanding_ttm = Column(Float)
    operating_cycle_ttm = Column(Float)
    days_of_payables_outstanding_ttm = Column(Float)
    cash_conversion_cycle_ttm = Column(Float)
    receivables_turnover_ttm = Column(Float)
    payables_turnover_ttm = Column(Float)
    inventory_turnover_ttm = Column(Float)
    fixed_asset_turnover_ttm = Column(Float)
    asset_turnover_ttm = Column(Float)

    # Multiples
    enterprise_value_multiple_ttm = Column(Float)
    company_equity_multiplier_ttm = Column(Float)
