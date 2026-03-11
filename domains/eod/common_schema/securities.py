from sqlalchemy import Column, String, Integer

from tiger_api.infra.transition.schema import EntityMixin

# 公共字段 Mixin
class Security(EntityMixin):
    # symbol = Column(String, primary_key=True, nullable=False)
    code = Column(String, nullable=True)
    name = Column(String, nullable=True)
    country = Column(String, nullable=True)
    exchange = Column(String, nullable=True)
    currency = Column(String, nullable=True)
    type = Column(String, nullable=True)
    isin = Column(String, nullable=True)
    delisted = Column(Integer)
