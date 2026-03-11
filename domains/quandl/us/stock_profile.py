from sqlalchemy.orm import declarative_base

from tiger_api.infra.transition.db_manager import DBManager
from tiger_api.domains.quandl.common_schema.financials import BalanceSheet, IncomeStatement, CashFlowStatement, FinancialFactors
from tiger_api.domains.quandl.common_schema.tickers_list import Security
from tiger_api.infra.registry.table_registry import DatasetMeta
# Create a base class for the ORM models
Base = declarative_base()



class QuandlUSStock1YBalanceSheet(BalanceSheet):
    __tablename__ = "quandl_us_stock_1y_balance_sheet"
    __name_meta__ = DatasetMeta(
        provider="quandl",
        region="us",
        sec_type="stock",
        frequency="1y",
        name="balance_sheet",  
        category="transition"
    )


class QuandlUSStock1YIncomeStatement(IncomeStatement):
    __tablename__ = "quandl_us_stock_1y_income_statement"
    __name_meta__ = DatasetMeta(
        provider="quandl",
        region="us",
        sec_type="stock",
        frequency="1y",
        name="income_statement",
        category="transition"
    )


class QuandlUSStock1YCashflowStatement(CashFlowStatement):
    __tablename__ = "quandl_us_stock_1y_cashflow_statement"
    __name_meta__ = DatasetMeta(
        provider="quandl",
        region="us",
        sec_type="stock",
        frequency="1y",
        name="cashflow_statement",
        category="transition"
    )


class QuandlUSStock1YFinancialFactors(FinancialFactors):
    __tablename__ = "quandl_us_stock_1y_financial_factors"
    __name_meta__ = DatasetMeta(
        provider="quandl",
        region="us",
        sec_type="stock",
        frequency="1y",
        name="financial_factors",
        category="transition"
    )


class QuandlUSStock1DCommonStock(Security):
    __tablename__ = "quandl_us_stock_1d_common_stock"
    __name_meta__ = DatasetMeta(
        provider="quandl",
        region="us",
        sec_type="stock",
        frequency="1d",
        name="common_stock",
        category="transition"
    )


# Register the models with the Cache
# DBManager.register_schema("quandl", "us", "stock")