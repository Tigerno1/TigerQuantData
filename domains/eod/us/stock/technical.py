from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, ForeignKey

from tiger_api.domains.eod.common_schema.analyst_ratings import AnalystRatings
from tiger_api.domains.eod.common_schema.earnings import HistoryEarnings, TrendEarnings, AnnualEarnings
from tiger_api.domains.eod.common_schema.esg_scores import ESGScores, ActivitiesInvolvement
from tiger_api.domains.eod.common_schema.highlights import Highlights
from tiger_api.domains.eod.common_schema.holders import InstitutionsHolders, FundsHolders
from tiger_api.domains.eod.common_schema.insider_transactions import InsiderTransactions
from tiger_api.domains.eod.common_schema.share_stats import ShareStats
from tiger_api.domains.eod.common_schema.splits_dividends import SplitsDividends, NumberDividendsByYear
from tiger_api.domains.eod.common_schema.technicals import Technicals
from tiger_api.domains.eod.common_schema.valuation import Valuation

from tiger_api.infra.registry.table_registry import DatasetMeta
from .base import Base
# ----------------------------
# Fundamentals / Earnings / Analyst
# ----------------------------

class EODUSStock1DAnalystRatings(AnalystRatings, Base):
    __tablename__ = "eod_us_stock_1d_analyst_ratings"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "analyst_ratings", "transition")


class EODUSStock1DHistoryEarnings(HistoryEarnings, Base):
    __tablename__ = "eod_us_stock_1d_history_earnings"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "history_earnings", "transition")


class EODUSStock1DTrendEarnings(TrendEarnings, Base):
    __tablename__ = "eod_us_stock_1d_trend_earnings"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "trend_earnings", "transition")


class EODUSStock1DAnnualEarnings(AnnualEarnings, Base):
    __tablename__ = "eod_us_stock_1d_annual_earnings"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "annual_earnings", "transition")


# ----------------------------
# ESG (parent/child)
# ----------------------------

class EODUSStock1DESGScores(ESGScores, Base):
    __tablename__ = "eod_us_stock_1d_esg_scores"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "esg_scores", "transition")

    activities_involvement = relationship(
        "EODUSStockActivitiesInvolvement",
        cascade="all, delete-orphan",
        back_populates="parent",
        passive_deletes=True,
    )


class EODUSStockActivitiesInvolvement(ActivitiesInvolvement, Base):
    __tablename__ = "eod_us_stock_activities_involvement"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "static", "activities_involvement", "transition")

    main_id = Column(
        Integer,
        ForeignKey("eod_us_stock_1d_esg_scores.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    parent = relationship(
        "EODUSStock1DESGScores",
        back_populates="activities_involvement",
    )



# ----------------------------
# Other transition / holders / insiders
# ----------------------------

class EODUSStock1DHighlights(Highlights, Base):
    __tablename__ = "eod_us_stock_1d_highlights"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "highlights", "transition")


class EODUSStock1DInstitutionsHolders(InstitutionsHolders, Base):
    __tablename__ = "eod_us_stock_1d_institutions_holders"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "institutions_holders", "transition")


class EODUSStock1DFundsHolders(FundsHolders, Base):
    __tablename__ = "eod_us_stock_1d_funds_holders"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "funds_holders", "transition")


class EODUSStock1DInsiderTransactions(InsiderTransactions, Base):
    __tablename__ = "eod_us_stock_1d_insider_transactions"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "insider_transactions", "transition")

# ----------------------------
# Share stats / splits-dividends / technicals / basics / valuation
# ----------------------------

class EODUSStock1DShareStats(ShareStats, Base):
    __tablename__ = "eod_us_stock_1d_share_stats"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "share_stats", "transition")


class EODUSStock1DSplitsDividends(SplitsDividends, Base):
    __tablename__ = "eod_us_stock_1d_split_dividends"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "splits_dividends", "transition")

    dividends_by_year = relationship(
        "EODUSStockNumberDividendsByYear",
        cascade="all, delete-orphan",
        back_populates="parent",
        passive_deletes=True,
    )


class EODUSStockNumberDividendsByYear(NumberDividendsByYear, Base):
    __tablename__ = "eod_us_stock_number_dividends_by_year"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "static", "number_dividends_by_year", "transition")

    main_id = Column(
        String(32),
        ForeignKey("eod_us_stock_1d_split_dividends.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    parent = relationship(
        "EODUSStock1DSplitsDividends",
        back_populates="dividends_by_year",
    )


class EODUSStock1DTechnicals(Technicals, Base):
    __tablename__ = "eod_us_stock_1d_technicals"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "technicals", "transition")



class EODUSStock1DValuation(Valuation, Base):
    __tablename__ = "eod_us_stock_1d_valuation"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "valuation", "transition")

