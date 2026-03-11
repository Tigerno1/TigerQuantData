from sqlalchemy import (
    Column, Integer, BigInteger, SmallInteger, String, Date, Float, CHAR,
    UniqueConstraint, Index
)
from tiger_api.infra.transition.schema import DateMixin, Base

class SimFinCashFlow(DateMixin):

    id = Column(BigInteger, primary_key=True)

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

    net_income_starting_line = Column(Float, nullable=True)
    da = Column(Float, nullable=True)
    provision_loan_losses = Column(Float, nullable=True)
    non_cash_items = Column(Float, nullable=True)
    change_working_capital = Column(Float, nullable=True)
    net_cfo = Column(Float, nullable=True)

    change_fixed_assets_intangibles = Column(Float, nullable=True)
    net_change_loans_interbank = Column(Float, nullable=True)
    net_cash_acq_divest = Column(Float, nullable=True)
    net_cfi = Column(Float, nullable=True)

    dividends_paid = Column(Float, nullable=True)
    cash_repayment_debt = Column(Float, nullable=True)
    cash_repurchase_equity = Column(Float, nullable=True)
    net_cff = Column(Float, nullable=True)

    fx_effect = Column(Float, nullable=True)
    net_change_cash = Column(Float, nullable=True)



class SimFinCashFlowInsurance(Base):

    id = Column(BigInteger, primary_key=True)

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

    net_income_starting_line = Column(Float, nullable=True)
    da = Column(Float, nullable=True)
    non_cash_items = Column(Float, nullable=True)
    net_cfo = Column(Float, nullable=True)

    change_fixed_assets_intangibles = Column(Float, nullable=True)
    net_change_investments = Column(Float, nullable=True)
    net_cfi = Column(Float, nullable=True)

    dividends_paid = Column(Float, nullable=True)
    cash_repayment_debt = Column(Float, nullable=True)
    cash_repurchase_equity = Column(Float, nullable=True)
    net_cff = Column(Float, nullable=True)

    fx_effect = Column(Float, nullable=True)
    net_change_cash = Column(Float, nullable=True)

  
