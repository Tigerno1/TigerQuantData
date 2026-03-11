from sqlalchemy import Column, String, Boolean, Text, Integer

from tiger_api.infra.transition.schema import DateMixin, BaseMixin


# 通用信息类
class General(DateMixin):
    __abstract__ = True  # 这是一个抽象基类，不直接映射到数据库表
    type = Column(String(length=32))
    name = Column(String(length=64))
    exchange = Column(String(length=32))
    currency_code = Column(String(length=32))
    currency_name = Column(String(length=32))
    currency_symbol = Column(String(length=32))
    country_name = Column(String(length=32))
    country_iso = Column(String(length=32))
    open_figi = Column(String(length=32))
    isin = Column(String(length=32))
    lei = Column(String(length=32))
    primary_ticker = Column(String(length=32))
    cusip = Column(String(length=32))
    cik = Column(String(length=32))
    employer_id_number = Column(String(length=32))
    fiscal_year_end = Column(String(length=32))
    ipo_date = Column(String(length=32))
    international_domestic = Column(String(length=32))
    sector = Column(String(length=32))
    industry = Column(String(length=64))
    gic_sector = Column(String(length=64))
    gic_group = Column(String(length=64))
    gic_industry = Column(String(length=64))
    gic_sub_industry = Column(String(length=64))
    home_category = Column(String(length=32))
    is_delisted = Column(Boolean)
    description = Column(Text)
    address = Column(Text)
    phone = Column(String(length=32))
    web_url = Column(Text)
    logo_url = Column(Text)
    full_time_employees = Column(Integer)
    updated_at = Column(String(length=32))

# 地址类
class Address(BaseMixin):
    __abstract__ = True  # 这是一个抽象基类，不直接映射到数据库表
    street = Column(String)
    city = Column(String)
    state = Column(String)
    country = Column(String)
    zip = Column(String)

# 列表类
class Listing(BaseMixin):
    __abstract__ = True  # 这是一个抽象基类，不直接映射到数据库表
    code = Column(String)
    exchange = Column(String)
    name = Column(String)

# 高管类
class Officer(BaseMixin):
    __abstract__ = True  # 这是一个抽象基类，不直接映射到数据库表
    name = Column(String)
    title = Column(String)
    year_born = Column(String)
