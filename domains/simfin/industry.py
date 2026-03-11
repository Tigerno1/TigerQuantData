from sqlalchemy import Column, Integer, String
from tiger_api.infra.transition.schema import BaseMixin

class SimFinIndustry(BaseMixin):
    industry_id = Column(Integer, primary_key=True)
    industry = Column(String(128), nullable=False)
    sector = Column(String(128), nullable=False)
