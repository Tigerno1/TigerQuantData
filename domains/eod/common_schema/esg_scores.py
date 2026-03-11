from sqlalchemy import Column, Float, JSON, Integer, Text, String, ForeignKey

from tiger_api.infra.transition.schema import DateMixin, BaseMixin

class ESGScores(DateMixin):
    disclaimer = Column(Text)
    total_esg = Column(Float)
    total_esg_percentile = Column(Float)
    environment_score = Column(Float)
    environment_score_percentile = Column(Float)
    social_score = Column(Float)
    social_score_percentile = Column(Float)
    governance_score = Column(Float)
    governance_score_percentile = Column(Float)
    controversy_level = Column(Integer)

class ActivitiesInvolvement(BaseMixin):
    activity = Column(String)
    involvement = Column(String)   
  