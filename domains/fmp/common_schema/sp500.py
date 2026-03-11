from sqlalchemy import Column, String, Date, Integer

from tiger_api.infra.transition.schema import IndexMixin


class SP500Component(IndexMixin):

    # 可设置 symbol + date_added 联合唯一
    start_date = Column(String(32))
    end_date = Column(String(32))
    symbol = Column(String(10), primary_key=True)
    security = Column(String(128))
    gics_sector = Column(String(64))
    gics_sub_industry = Column(String(128))
    headquarters_location = Column(String(128))
    date_added = Column(Date, nullable=True)
    date_removed = Column(Date, nullable=True)  # ✅ None 表示当前仍在指数中
    cik = Column(String(10), nullable=True)
    founded = Column(Integer, nullable=True) 



    
