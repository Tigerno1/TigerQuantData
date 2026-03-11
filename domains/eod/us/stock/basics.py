from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship

from .base import Base
from tiger_api.domains.eod.common_schema.general import General, Address, Listing, Officer
from tiger_api.domains.eod.common_schema.securities import Security
from tiger_api.infra.registry.table_registry import DatasetMeta
# ----------------------------
# Tickers 
# ----------------------------

class EODUSStockBasics(Security, Base):
    __tablename__ = "eod_us_stock_basics"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "static", "basics", "transition")


# ----------------------------
# General (parent + children)
# # ----------------------------

class EODUSStock1DGeneral(General, Base):
    __tablename__ = "eod_us_stock_1d_general"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "1d", "general", "transition")

    address_data = relationship(
        "EODUSStockAddressData",
        cascade="all, delete-orphan",
        back_populates="general",
    )

    listings = relationship(
        "EODUSStockListings",
        cascade="all, delete-orphan",
        back_populates="general",
    )

    officers = relationship(
        "EODUSStockOfficers",
        cascade="all, delete-orphan",
        back_populates="general",
    )


class EODUSStockAddressData(Address, Base):
    __tablename__ = "eod_us_stock_address_data"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "static", "address_data", "transition")

    # 1:1
    main_id = Column(
        String(32),
        ForeignKey("eod_us_stock_1d_general.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
        index=True,
    )

    general = relationship(
        "EODUSStock1DGeneral",
        back_populates="address_data",
    )


class EODUSStockListings(Listing, Base):
    __tablename__ = "eod_us_stock_listings"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "statics", "listings", "transition")

    main_id = Column(
        String(32),
        ForeignKey("eod_us_stock_1d_general.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    general = relationship(
        "EODUSStock1DGeneral",
        back_populates="listings",
    )


class EODUSStockOfficers(Officer, Base):
    __tablename__ = "eod_us_stock_officers"
    __dataset_meta__ = DatasetMeta("eod", "us", "stock", "static", "officers", "transition")

    main_id = Column(
        String(32),
        ForeignKey("eod_us_stock_1d_general.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    general = relationship(
        "EODUSStock1DGeneral",
        back_populates="officers",
    )

