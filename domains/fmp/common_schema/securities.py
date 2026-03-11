from sqlalchemy import Column, String, Integer, Float, Date
from tiger_api.infra.transition.schema import EntityMixin


class Security:
    """
    股票基本信息表 Schema
    """
    __tablename__ = "fmp_us_stock_codes"

    # id = Column(Integer, primary_key=True, autoincrement=True, comment="主键 ID")
    code = Column(String, nullable=False, unique=True, comment="股票代码")
    name = Column(String, nullable=True, comment="公司名称")
    price = Column(Float, nullable=True, comment="当前价格")
    exchange = Column(String, nullable=True, comment="交易所名称")
    exchange_short_name = Column(String, nullable=True, comment="交易所简称")
    type = Column(String, nullable=True, comment="股票类型")
    sector = Column(String, nullable=True, comment="行业")
    industry = Column(String, nullable=True, comment="子行业")
    ipo_date = Column(Date, nullable=True, comment="上市日期")

