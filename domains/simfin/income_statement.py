"""Simplified SimFin income statement schemas with common base.

This module defines two declarative mixins that correspond to the
standard and insurance-specific income statements returned by the
SimFin API.  Duplicate fields have been factored into a shared base
class to reduce boilerplate, and each table has an explicit
``__tablename__`` to make SQLAlchemy usage predictable.
"""

from sqlalchemy import Column, Integer, SmallInteger, String, Date, Float, CHAR
from tiger_api.infra.transition.schema import DateMixin


class SimFinIncomeStatementBase(DateMixin):
    """Fields common to all SimFin income statement records."""

    ticker = Column(String(32), nullable=False)
    simfin_id = Column(Integer, nullable=False)
    currency = Column(CHAR(3), nullable=False)

    fiscal_year = Column(SmallInteger, nullable=False)
    fiscal_period = Column(String(8), nullable=False)

    report_date = Column(Date, nullable=True)
    publish_date = Column(Date, nullable=True)
    restated_date = Column(Date, nullable=True)

    shares_basic = Column(Float, nullable=True)
    shares_diluted = Column(Float, nullable=True)

    revenue = Column(Float, nullable=True)

    # core profit items that appear in both general and insurance
    operating_income = Column(Float, nullable=True)
    pretax_income = Column(Float, nullable=True)
    income_tax_net = Column(Float, nullable=True)

    income_cont_ops = Column(Float, nullable=True)
    net_extraordinary = Column(Float, nullable=True)
    net_income = Column(Float, nullable=True)
    net_income_common = Column(Float, nullable=True)


class SimFinIncomeStatement(SimFinIncomeStatementBase):
    """Detailed statement for non‑insurance companies."""

    __tablename__ = "simfin_income_statement"

    cost_of_revenue = Column(Float, nullable=True)
    gross_profit = Column(Float, nullable=True)
    operating_expenses = Column(Float, nullable=True)
    sga = Column(Float, nullable=True)
    rnd = Column(Float, nullable=True)
    da = Column(Float, nullable=True)

    non_operating_income = Column(Float, nullable=True)
    interest_expense_net = Column(Float, nullable=True)

    pretax_income_adj = Column(Float, nullable=True)
    abnormal_gains_losses = Column(Float, nullable=True)


class SimFinIncomeStatementInsurance(SimFinIncomeStatementBase):
    """Specialised fields for insurance companies."""

    __tablename__ = "simfin_income_statement_insurance"

    total_claims_losses = Column(Float, nullable=True)
    income_affiliates_net = Column(Float, nullable=True)
