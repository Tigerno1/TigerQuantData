SIMFIN_COMPANY_COLUMN_MAP = {
    "Ticker": "ticker",
    "SimFinId": "simfin_id",
    "Company Name": "company_name",
    "IndustryId": "industry_id",
    "ISIN": "isin",
    "End of financial year (month)": "fiscal_year_end_month",
    "Number Employees": "employees",
    "Business Summary": "business_summary",
    "Market": "market",
    "CIK": "cik",
    "Main Currency": "main_currency",
}


SIMFIN_INCOME_STATEMENT_COLUMN_MAP = {
    "Ticker": "ticker",
    "SimFinId": "simfin_id",
    "Currency": "currency",
    "Fiscal Year": "fiscal_year",
    "Fiscal Period": "fiscal_period",
    "Report Date": "report_date",
    "Publish Date": "publish_date",
    "Restated Date": "restated_date",
    "Shares (Basic)": "shares_basic",
    "Shares (Diluted)": "shares_diluted",
    "Revenue": "revenue",
    "Cost of Revenue": "cost_of_revenue",
    "Gross Profit": "gross_profit",
    "Operating Expenses": "operating_expenses",
    "Selling, General & Administrative": "sga",
    "Research & Development": "rnd",
    "Depreciation & Amortization": "da",
    "Operating Income (Loss)": "operating_income",
    "Non-Operating Income (Loss)": "non_operating_income",
    "Interest Expense, Net": "interest_expense_net",
    "Pretax Income (Loss), Adj.": "pretax_income_adj",
    "Abnormal Gains (Losses)": "abnormal_gains_losses",
    "Pretax Income (Loss)": "pretax_income",
    "Income Tax (Expense) Benefit, Net": "income_tax_net",
    "Income (Loss) from Continuing Operations": "income_cont_ops",
    "Net Extraordinary Gains (Losses)": "net_extraordinary",
    "Net Income": "net_income",
    "Net Income (Common)": "net_income_common",
}

SIMFIN_BALANCE_SHEET_COLUMN_MAP = {
    "Ticker": "ticker",
    "SimFinId": "simfin_id",
    "Currency": "currency",
    "Fiscal Year": "fiscal_year",
    "Fiscal Period": "fiscal_period",
    "Report Date": "report_date",
    "Publish Date": "publish_date",
    "Restated Date": "restated_date",
    "Shares (Basic)": "shares_basic",
    "Shares (Diluted)": "shares_diluted",

    "Cash, Cash Equivalents & Short Term Investments": "cash_st_investments",
    "Interbank Assets": "interbank_assets",
    "Short & Long Term Investments": "st_lt_investments",
    "Accounts & Notes Receivable": "accounts_notes_receivable",
    "Net Loans": "net_loans",
    "Net Fixed Assets": "net_fixed_assets",
    "Total Assets": "total_assets",

    "Total Deposits": "total_deposits",
    "Short Term Debt": "short_term_debt",
    "Long Term Debt": "long_term_debt",
    "Total Liabilities": "total_liabilities",

    "Preferred Equity": "preferred_equity",
    "Share Capital & Additional Paid-In Capital": "share_cap_apic",
    "Treasury Stock": "treasury_stock",
    "Retained Earnings": "retained_earnings",
    "Total Equity": "total_equity",

    "Total Liabilities & Equity": "total_liabilities_equity",
}

SIMFIN_BALANCE_SHEET_COLUMN_MAP = {
    "Ticker": "ticker",
    "SimFinId": "simfin_id",
    "Currency": "currency",
    "Fiscal Year": "fiscal_year",
    "Fiscal Period": "fiscal_period",
    "Report Date": "report_date",
    "Publish Date": "publish_date",
    "Restated Date": "restated_date",
    "Shares (Basic)": "shares_basic",
    "Shares (Diluted)": "shares_diluted",

    "Cash, Cash Equivalents & Short Term Investments": "cash_st_investments",
    "Accounts & Notes Receivable": "accounts_notes_receivable",
    "Inventories": "inventories",
    "Total Current Assets": "total_current_assets",

    "Property, Plant & Equipment, Net": "ppe_net",
    "Long Term Investments & Receivables": "lt_investments_receivables",
    "Other Long Term Assets": "other_lt_assets",
    "Total Noncurrent Assets": "total_noncurrent_assets",

    "Total Assets": "total_assets",

    "Payables & Accruals": "payables_accruals",
    "Short Term Debt": "short_term_debt",
    "Total Current Liabilities": "total_current_liabilities",

    "Long Term Debt": "long_term_debt",
    "Total Noncurrent Liabilities": "total_noncurrent_liabilities",

    "Total Liabilities": "total_liabilities",

    "Share Capital & Additional Paid-In Capital": "share_cap_apic",
    "Treasury Stock": "treasury_stock",
    "Retained Earnings": "retained_earnings",
    "Total Equity": "total_equity",

    "Total Liabilities & Equity": "total_liabilities_equity",
}

SIMFIN_BALANCE_SHEET_INSURANCE_COLUMN_MAP = {
    "Ticker": "ticker",
    "SimFinId": "simfin_id",
    "Currency": "currency",
    "Fiscal Year": "fiscal_year",
    "Fiscal Period": "fiscal_period",
    "Report Date": "report_date",
    "Publish Date": "publish_date",
    "Restated Date": "restated_date",
    "Shares (Basic)": "shares_basic",
    "Shares (Diluted)": "shares_diluted",

    "Total Investments": "total_investments",
    "Cash, Cash Equivalents & Short Term Investments": "cash_st_investments",
    "Accounts & Notes Receivable": "accounts_notes_receivable",
    "Property, Plant & Equipment, Net": "ppe_net",
    "Total Assets": "total_assets",

    "Insurance Reserves": "insurance_reserves",
    "Short Term Debt": "short_term_debt",
    "Long Term Debt": "long_term_debt",
    "Total Liabilities": "total_liabilities",

    "Preferred Equity": "preferred_equity",
    "Policyholders Equity": "policyholders_equity",
    "Share Capital & Additional Paid-In Capital": "share_cap_apic",
    "Treasury Stock": "treasury_stock",
    "Retained Earnings": "retained_earnings",
    "Total Equity": "total_equity",

    "Total Liabilities & Equity": "total_liabilities_equity",
}


SIMFIN_CASH_FLOW_COLUMN_MAP = {
    "Ticker": "ticker",
    "SimFinId": "simfin_id",
    "Currency": "currency",
    "Fiscal Year": "fiscal_year",
    "Fiscal Period": "fiscal_period",
    "Report Date": "report_date",
    "Publish Date": "publish_date",
    "Restated Date": "restated_date",
    "Shares (Basic)": "shares_basic",
    "Shares (Diluted)": "shares_diluted",

    "Net Income/Starting Line": "net_income_starting_line",
    "Depreciation & Amortization": "da",
    "Provision for Loan Losses": "provision_loan_losses",
    "Non-Cash Items": "non_cash_items",
    "Change in Working Capital": "change_working_capital",
    "Net Cash from Operating Activities": "net_cfo",

    "Change in Fixed Assets & Intangibles": "change_fixed_assets_intangibles",
    "Net Change in Loans & Interbank": "net_change_loans_interbank",
    "Net Cash from Acquisitions & Divestitures": "net_cash_acq_divest",
    "Net Cash from Investing Activities": "net_cfi",

    "Dividends Paid": "dividends_paid",
    "Cash from (Repayment of) Debt": "cash_repayment_debt",
    "Cash from (Repurchase of) Equity": "cash_repurchase_equity",
    "Net Cash from Financing Activities": "net_cff",

    "Effect of Foreign Exchange Rates": "fx_effect",
    "Net Change in Cash": "net_change_cash",
}

SIMFIN_INCOME_STATEMENT_INSURANCE_COLUMN_MAP = {
    "Ticker": "ticker",
    "SimFinId": "simfin_id",
    "Currency": "currency",
    "Fiscal Year": "fiscal_year",
    "Fiscal Period": "fiscal_period",
    "Report Date": "report_date",
    "Publish Date": "publish_date",
    "Restated Date": "restated_date",
    "Shares (Basic)": "shares_basic",
    "Shares (Diluted)": "shares_diluted",

    "Revenue": "revenue",
    "Total Claims & Losses": "total_claims_losses",
    "Operating Income (Loss)": "operating_income",
    "Pretax Income (Loss)": "pretax_income",
    "Income Tax (Expense) Benefit, Net": "income_tax_net",
    "Income (Loss) from Affiliates, Net of Taxes": "income_affiliates_net",
    "Income (Loss) from Continuing Operations": "income_cont_ops",
    "Net Extraordinary Gains (Losses)": "net_extraordinary",
    "Net Income": "net_income",
    "Net Income (Common)": "net_income_common",
}

SIMFIN_CASH_FLOW_INSURANCE_COLUMN_MAP = {
    "Ticker": "ticker",
    "SimFinId": "simfin_id",
    "Currency": "currency",
    "Fiscal Year": "fiscal_year",
    "Fiscal Period": "fiscal_period",
    "Report Date": "report_date",
    "Publish Date": "publish_date",
    "Restated Date": "restated_date",
    "Shares (Basic)": "shares_basic",
    "Shares (Diluted)": "shares_diluted",

    "Net Income/Starting Line": "net_income_starting_line",
    "Depreciation & Amortization": "da",
    "Non-Cash Items": "non_cash_items",
    "Net Cash from Operating Activities": "net_cfo",

    "Change in Fixed Assets & Intangibles": "change_fixed_assets_intangibles",
    "Net Change in Investments": "net_change_investments",
    "Net Cash from Investing Activities": "net_cfi",

    "Dividends Paid": "dividends_paid",
    "Cash from (Repayment of) Debt": "cash_repayment_debt",
    "Cash from (Repurchase of) Equity": "cash_repurchase_equity",
    "Net Cash from Financing Activities": "net_cff",

    "Effect of Foreign Exchange Rates": "fx_effect",
    "Net Change in Cash": "net_change_cash",
}

SIMFIN_INDUSTRY_COLUMN_MAP = {
    "icker": "industry_id",
    "Industry": "industry",
    "Sector": "sector",
}

