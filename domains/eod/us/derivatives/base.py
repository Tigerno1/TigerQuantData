from tiger_api.infra.registry.table_registry import DatasetMeta
from tiger_api.infra.transition.db_manager import DBManager
from common_schema.securities import Security
from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Preferred Stock
class EODUSPreferedStockBasics(Security, Base):
    __tablename__ = "eod_us_prefered_stock_list"
    __dataset_meta__ = DatasetMeta(
        provider="eod",
        region="us",
        sec_type="prefered_stock",
        freq="static",
        name="basics",
        category="transition",
    )


# Fund
class EODUSFundBasics(Security, Base):
    __tablename__ = "eod_us_fund_list"
    __dataset_meta__ = DatasetMeta(
        provider="eod",
        region="us",
        sec_type="fund",
        freq="static",
        name="basics",
        category="transition",
    )


# Mutual Fund
class EODUSMutualFundBasics(Security, Base):
    __tablename__ = "eod_us_mutual_fund_list"
    __dataset_meta__ = DatasetMeta(
        provider="eod",
        region="us",
        sec_type="mutual_fund",
        freq="static",
        name="basics",
        category="transition",
    )


# ETF
class EODUSETFBasics(Security, Base):
    __tablename__ = "eod_us_etf_list"
    __dataset_meta__ = DatasetMeta(
        provider="eod",
        region="us",
        sec_type="etf",
        freq="static",
        name="basics",
        category="transition",
    )


# ETC
class EODUSETCBasics(Security, Base):
    __tablename__ = "eod_us_etc_list"
    __dataset_meta__ = DatasetMeta(
        provider="eod",
        region="us",
        sec_type="etc",
        freq="static",
        name="basics",
        category="transition",
    )


# Unit
class EODUSUnitBasics(Security, Base):
    __tablename__ = "eod_us_unit_list"
    __dataset_meta__ = DatasetMeta(
        provider="eod",
        region="us",
        sec_type="unit",
        freq="static",
        name="basics",
        category="transition",
    )


# Note
class EODUSNoteBasics(Security, Base):
    __tablename__ = "eod_us_note_list"
    __dataset_meta__ = DatasetMeta(
        provider="eod",
        region="us",
        sec_type="note",
        freq="static",
        name="basics",
        category="transition",
    )


# Bond
class EODUSBondBasics(Security, Base):
    __tablename__ = "eod_us_bond_list"
    __dataset_meta__ = DatasetMeta(
        provider="eod",
        region="us",
        sec_type="bond",
        freq="static",
        name="basics",
        category="transition",
    )


# CEF
class EODUSCEFBasics(Security, Base):
    __tablename__ = "eod_us_cef_list"
    __dataset_meta__ = DatasetMeta(
        provider="eod",
        region="us",
        sec_type="cef",
        freq="static",
        name="basics",
        category="transition",
    )


# 注册 schema
DBManager.register_schema("eod", "us", "derivatives", Base)
