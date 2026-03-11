from sqlalchemy import Column, String, Float, Integer, Date

from tiger_api.infra.transition.schema import DateMixin


class CompanyRatings(DateMixin):
    """
    Domain class for storing stock rating details.
    """
    date = Column(String)
    rating = Column(String)
    rating_score = Column(Integer)
    rating_recommendation = Column(String)
    dcf_score = Column(Integer)
    dcf_recommendation = Column(String)
    roe_score = Column(Integer)
    roe_recommendation = Column(String)
    roa_score = Column(Integer)
    roa_recommendation = Column(String)
    de_score = Column(Integer)
    de_recommendation = Column(String)
    pe_recommendation = Column(String)
    pb_score = Column(Integer)
    pb_recommendation = Column(String)

