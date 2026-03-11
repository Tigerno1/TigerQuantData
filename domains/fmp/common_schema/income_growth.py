from sqlalchemy import Column, String, Float, DateTime
from datetime import datetime
from typing import Dict
from sqlalchemy.orm import declarative_base

from tiger_api.infra.transition.schema import DateMixin
from tiger_api.infra.transition.db_manager import DBManager 
from utils.data_converter import DataConverter

Base = declarative_base()

class IncomeGrowth(DateMixin):
    """
    Domain class for storing financial growth metrics.
    """
    period = Column(String, nullable=False)
    calendar_year = Column(String, nullable=False)

    # Growth metrics
    growth_revenue = Column(Float, nullable=True)
    growth_cost_of_revenue = Column(Float, nullable=True)
    growth_gross_profit = Column(Float, nullable=True)
    growth_gross_profit_ratio = Column(Float, nullable=True)
    growth_research_and_development_expenses = Column(Float, nullable=True)
    growth_general_and_administrative_expenses = Column(Float, nullable=True)
    growth_selling_general_and_administrative_expenses = Column(Float, nullable=True)
    growth_selling_and_marketing_expenses = Column(Float, nullable=True)
    growth_other_expenses = Column(Float, nullable=True)
    growth_operating_expenses = Column(Float, nullable=True)
    growth_cost_and_expenses = Column(Float, nullable=True)
    growth_interest_expense = Column(Float, nullable=True)
    growth_interest_income = Column(Float, nullable=True)
    growth_depreciation_and_amortization = Column(Float, nullable=True)
    growth_ebitda = Column(Float, nullable=True)
    growth_ebitda_ratio = Column(Float, nullable=True)
    growth_operating_income = Column(Float, nullable=True)
    growth_operating_income_ratio = Column(Float, nullable=True)
    growth_total_other_income_expenses_net = Column(Float, nullable=True)
    growth_income_before_tax = Column(Float, nullable=True)
    growth_income_before_tax_ratio = Column(Float, nullable=True)
    growth_income_tax_expense = Column(Float, nullable=True)
    growth_net_income = Column(Float, nullable=True)
    growth_net_income_ratio = Column(Float, nullable=True)
    growth_eps = Column(Float, nullable=True)
    growth_eps_diluted = Column(Float, nullable=True)
    growth_weighted_average_shs_out = Column(Float, nullable=True)
    growth_weighted_average_shs_out_dil = Column(Float, nullable=True)

    # Metadata
    updated_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, nullable=False)

