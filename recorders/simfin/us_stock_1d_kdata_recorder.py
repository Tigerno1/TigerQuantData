"""Recorder for SimFin daily price data (1d kdata).

This mirrors the implementation from zvt_simfin_api but uses the Tiger API
base recorder and schema definitions.  Column mappings are defined here.
"""

from tiger_api.recorders.simfin.common import BaseSimFinRecorder
from tiger_api.domains.simfin.us.stock_1d_kdata import USStock1dKdata

# mapping from SimFin column names to our ORM field names
STOCK_1D_MAP = {
    "Ticker": "code",
    "Open": "open",
    "Low": "low",
    "High": "high",
    "Close": "close",
    "Adj. Close": "adj_close",
    "Dividend": "dividend",
    "Volume": "volume",
    "Shares Outstanding": "shares_outstanding",
}


class USStock1DKdataRecorder(BaseSimFinRecorder):
    provider = "simfin"  # used in logging/DB
    data_schema = USStock1dKdata

    datasets = ["shareprices"]
    market = "us"
    variant = "latest"

    def get_data_map(self):
        return STOCK_1D_MAP


__all__ = ["USStock1DKdataRecorder"]
