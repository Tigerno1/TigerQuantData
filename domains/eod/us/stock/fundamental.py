

from tiger_api.domains.eod.common_schema.financials import BalanceSheet, IncomeStatement, CashflowStatement
from tiger_api.domains.eod.common_schema.outstanding_shares import OutstandingShares

from .base import Base
from tiger_api.infra.registry.table_registry import DatasetMeta
# ----------------------------
# Financial statements
# ----------------------------

class EODUSStock1QBalanceSheet(BalanceSheet, Base):
    __tablename__ = "eod_us_stock_1q_balance_sheet"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1q", "balance_sheet", "transition")


class EODUSStock1QIncomeStatement(IncomeStatement, Base):
    __tablename__ = "eod_us_stock_1q_income_statement"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1q", "income_statement", "transition")


class EODUSStock1QCashflowStatement(CashflowStatement, Base):
    __tablename__ = "eod_us_stock_1q_cashflow_statement"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1q", "cashflow_statement", "transition")


class EODUSStock1YBalanceSheet(BalanceSheet, Base):
    __tablename__ = "eod_us_stock_1y_balance_sheet"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1y", "balance_sheet", "transition")


class EODUSStock1YIncomeStatement(IncomeStatement, Base):
    __tablename__ = "eod_us_stock_1y_income_statement"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1y", "income_statement", "transition")


class EODUSStock1YCashflowStatement(CashflowStatement, Base):
    __tablename__ = "eod_us_stock_1y_cashflow_statement"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1y", "cashflow_statement", "transition")


class EODUSStock1QOutstandingShares(OutstandingShares, Base):
    __tablename__ = "eod_us_stock_1q_outstanding_shares"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1q", "outstanding_shares", "transition")


class EODUSStock1YOutstandingShares(OutstandingShares, Base):
    __tablename__ = "eod_us_stock_1y_outstanding_shares"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1y", "outstanding_shares", "transition")
