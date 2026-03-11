from sqlalchemy import Column, String, Date, Integer
from sqlalchemy.orm import declarative_base
from tiger_api.infra.transition.schema import IndexMixin
from tiger_api.infra.transition.db_manager import DBManager

Base = declarative_base()

class WIKIUSStockSP500List(IndexMixin, Base):
    __tablename__ = "wiki_us_stock_sp500_list"

    code = Column(String(10), primary_key=True, comment="股票代码")
    start_date = Column(String(20), comment="公司名称")
    end_date = Column(String(20), comment="行业大类")

# 注册到缓存系统
DBManager.register_schema("wiki", "us", "stock", Base)
