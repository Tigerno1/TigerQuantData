from sqlalchemy import Column, String, Float, BigInteger
 
from tiger_api.infra.transition.schema import DateMixin


class OwnersEarnings(DateMixin):
    """
    Domain class for storing owner earnings-related metrics.
    """
    date = Column(String, nullable=True)
    average_ppe = Column(Float, nullable=True)  # Average Property, Plant, and Equipment
    maintenance_capex = Column(BigInteger, nullable=True)  # Maintenance CAPEX
    owners_earnings = Column(BigInteger, nullable=True)  # Owner's Earnings
    growth_capex = Column(Float, nullable=True)  # Growth CAPEX
    owners_earnings_per_share = Column(Float, nullable=True)  # Owner's Earnings Per Share

    
