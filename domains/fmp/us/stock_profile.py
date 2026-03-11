from sqlalchemy.orm import declarative_base

from tiger_api.domains.fmp.common_schema.advanced_dcf import AdvancedDCF
from tiger_api.domains.fmp.common_schema.balance_growth import BalanceSheetGrowth
from tiger_api.domains.fmp.common_schema.balance_sheet import BalanceSheet
from tiger_api.domains.fmp.common_schema.cashflow_growth import CashflowGrowth
from tiger_api.domains.fmp.common_schema.cashflow_statment import CashFlowStatement
from tiger_api.domains.fmp.common_schema.company_rating import CompanyRatings
from tiger_api.domains.fmp.common_schema.discounted_cashflow import DiscountedCashFlow
from tiger_api.domains.fmp.common_schema.enterprise_values import EnterpriseValue
from tiger_api.domains.fmp.common_schema.financial_growth import FinancialGrowth
from tiger_api.domains.fmp.common_schema.financial_score import FinancialScore
from tiger_api.domains.fmp.common_schema.historical_rating import HistoricalRating
from tiger_api.domains.fmp.common_schema.income_growth import IncomeGrowth
from tiger_api.domains.fmp.common_schema.income_statement import IncomeStatement
from tiger_api.domains.fmp.common_schema.key_metrics import KeyMetrics
from tiger_api.domains.fmp.common_schema.key_metrics_ttm import KeyMetricsTTM
from tiger_api.domains.fmp.common_schema.levered_dcf import LeveredDCF
from tiger_api.domains.fmp.common_schema.owners_earning import OwnersEarnings
from tiger_api.domains.fmp.common_schema.ratios import Ratios
from tiger_api.domains.fmp.common_schema.ratios_ttm import RatiosTTM
from tiger_api.domains.fmp.common_schema.securities import Security
from tiger_api.domains.fmp.common_schema.sp500 import SP500Component

from tiger_api.infra.registry.table_registry import DatasetMeta
from tiger_api.infra.transition.db_manager import DBManager

Base = declarative_base()


# =========================
# DCF / Valuation (analytics)
# =========================

class FMPUSStock1YAdvancedDCF(AdvancedDCF, Base):
    __tablename__ = "fmp_us_stock_1y_advanced_dcf"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "advanced_dcf", "analytics")


class FMPUSStock1QDiscountedCashFlow(DiscountedCashFlow, Base):
    __tablename__ = "fmp_us_stock_1q_discounted_cash_flow"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "discounted_cash_flow", "analytics")


class FMPUSStock1YLeveredDCF(LeveredDCF, Base):
    __tablename__ = "fmp_us_stock_1y_levered_dcf"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "levered_dcf", "analytics")


# =========================
# Financial Statements (transition)
# =========================

class FMPUSStock1QBalanceSheet(BalanceSheet, Base):
    __tablename__ = "fmp_us_stock_1q_balance_sheet"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "balance_sheet")


class FMPUSStock1YBalanceSheet(BalanceSheet, Base):
    __tablename__ = "fmp_us_stock_1y_balance_sheet"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "balance_sheet")


class FMPUSStock1QIncomeStatement(IncomeStatement, Base):
    __tablename__ = "fmp_us_stock_1q_income_statement"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "income_statement")


class FMPUSStock1YIncomeStatement(IncomeStatement, Base):
    __tablename__ = "fmp_us_stock_1y_income_statement"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "income_statement")


class FMPUSStock1QCashflowStatemet(CashFlowStatement, Base):
    __tablename__ = "fmp_us_stock_1q_cashflow"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "cashflow_statement")


class FMPUSStock1YCashflowStatemet(CashFlowStatement, Base):
    __tablename__ = "fmp_us_stock_1y_cashflow"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "cashflow_statement")


# =========================
# Growth (analytics)
# =========================

class FMPUSStock1QBalanceSheetGrowth(BalanceSheetGrowth, Base):
    __tablename__ = "fmp_us_stock_1q_balance_sheet_growth"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "balance_sheet_growth", "analytics")


class FMPUSStock1YBalanceSheetGrowth(BalanceSheetGrowth, Base):
    __tablename__ = "fmp_us_stock_1y_balance_sheet_growth"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "balance_sheet_growth", "analytics")


class FMPUSStock1QIncomeGrowth(IncomeGrowth, Base):
    __tablename__ = "fmp_us_stock_1q_income_growth"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "income_growth", "analytics")


class FMPUSStock1YIncomeGrowth(IncomeGrowth, Base):
    __tablename__ = "fmp_us_stock_1y_income_growth"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "income_growth", "analytics")


class FMPUSStock1QCashflowGrowth(CashflowGrowth, Base):
    __tablename__ = "fmp_us_stock_1q_cashflow_growth"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "cashflow_growth", "analytics")


class FMPUSStock1YCashflowGrowth(CashflowGrowth, Base):
    __tablename__ = "fmp_us_stock_1y_cashflow_growth"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "cashflow_growth", "analytics")


class FMPUSStock1QFinancialGrowth(FinancialGrowth, Base):
    __tablename__ = "fmp_us_stock_1q_financial_growth"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "financial_growth", "analytics")


class FMPUSStock1YFinancialGrowth(FinancialGrowth, Base):
    __tablename__ = "fmp_us_stock_1y_financial_growth"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "financial_growth", "analytics")


# =========================
# Metrics / Ratios (analytics)
# =========================

class FMPUSStock1QKeyMetrics(KeyMetrics, Base):
    __tablename__ = "fmp_us_stock_1q_key_metrics"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "key_metrics", "analytics")


class FMPUSStock1YKeyMetrics(KeyMetrics, Base):
    __tablename__ = "fmp_us_stock_1y_key_metrics"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "key_metrics", "analytics")


class FMPUSStockTTMKeyMetrics(KeyMetricsTTM, Base):
    __tablename__ = "fmp_us_stock_ttm_key_metrics"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "ttm", "key_metrics", "analytics")


class FMPUSStock1QRatios(RatiosTTM, Base):
    __tablename__ = "fmp_us_stock_1q_ratios"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "ratios", "analytics")


class FMPUSStock1YRatios(Ratios, Base):
    __tablename__ = "fmp_us_stock_1y_ratios"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "ratios", "analytics")


class FMPUSStockTTMRatios(RatiosTTM, Base):
    __tablename__ = "fmp_us_stock_ttm_ratios"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "ttm", "ratios", "analytics")


# =========================
# Ratings / Scores (analytics)
# =========================

class FMPUSStock1QCompanyRatings(CompanyRatings):
    __tablename__ = "fmp_us_stock_1q_company_ratings"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "company_ratings", "analytics")


class FMPUSStock1QHistoricalRatings(HistoricalRating):
    __tablename__ = "fmp_us_stock_1q_historical_ratings"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "historical_ratings", "analytics")


class FMPUSStock1QFinancialScore(FinancialScore, Base):
    __tablename__ = "fmp_us_stock_1q_financial_score"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "financial_score", "analytics")


# =========================
# Owners Earnings (analytics)
# =========================

class FMPUSStock1QOwnersEarnings(OwnersEarnings, Base):
    __tablename__ = "fmp_us_stock_1q_owners_earnings"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "owners_earnings", "analytics")


class FMPUSStock1YOwnersEarnings(OwnersEarnings, Base):
    __tablename__ = "fmp_us_stock_1y_owners_earnings"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "owners_earnings", "analytics")


# =========================
# Enterprise Value (analytics)
# =========================

class USStock1QEnterpriseValue(EnterpriseValue, Base):
    __tablename__ = "us_stock_1q_enterprise_value_metrics"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1q", "enterprise_value", "analytics")


class USStock1YEnterpriseValue(EnterpriseValue, Base):
    __tablename__ = "us_stock_1y_enterprise_value_metrics"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "1y", "enterprise_value", "analytics")


# =========================
# Security / Universe (static transition)
# =========================

class FMPUSStockBasics(Security, Base):
    __tablename__ = "fmp_us_stock_basics"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "static", "security_master", "transition")


class FMPUSStockSP500List(SP500Component, Base):
    __tablename__ = "fmp_us_stock_sp500_list"
    __dataset_meta__ = DatasetMeta("fmp", "us", "stock", "static", "sp500_component", "transition")


# DBManager.register_schema("fmp", "us", "stock", Base)



