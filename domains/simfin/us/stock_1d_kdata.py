"""SimFin-specific schema definitions for U.S. equities.

This module was adapted from the zvt_simfin_api project and simplified
for use within tiger_api.  All Chinese comments were replaced with
English, and paths are kept explicit.
"""

from sqlalchemy.ext.declarative import declarative_base

from tiger_api.infra.transition.db_manager import DBManager

# Base class for SimFin kdata tables; additional tables can subclass this
SimfinKdataBase = declarative_base()


class USStock1dKdata(SimfinKdataBase):
    __tablename__ = "us_stock_1d_kdata"
    # columns are defined elsewhere or generated; keep class present for
    # SQLAlchemy to discover the table name.


# register with our DBManager so that the schema is known to the
# runtime; provider/region/sec_type matches "simfin/us/stock".
DBManager.register_schema(
    provider="simfin",
    region="us",
    sec_type="stock",
    base=SimfinKdataBase,
)
