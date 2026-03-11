from sys import path
from os import path as os_path
path.append((os_path.abspath(os_path.dirname(os_path.dirname(os_path.dirname(__file__))))))

from logger import get_logger
from tiger_api.infra.metadata.db_manager import Cache
from tiger_api.cleaners.cleaner import Cleaner
from tiger_api.recorders.recorder import Recorder
from domains.eod.prices import EODUSStock1DPrice
from domains.eod.tickers_list import EODUSStockBasics
from conf import EOD_API_KEY, EOD_BASE_URL, EOD_API_DEMO


class EODPriceCleaner(Cleaner):
    id_fields = ["code", "date"]
    date_field = "date"
    def __init__(self, enabled=True):
        super().__init__(enabled)

    def before_custom(self, data):
        code = self.context.get("symbol").split(".")[0]
        self.context.update({"code": code})
        return data
    
    def clean(self, data):
        code = self.context.get_code()
        cleaned_data = self.clean_list_data(data, code=code)
        return cleaned_data

class EODSecurityPriceRecorder(Recorder):
    base_url = EOD_BASE_URL
    api_token = EOD_API_KEY
    endpoint = "eod/{symbol}"
    params = {"fmt": "json"}

    def __init__(self, cleaner, query_params=None, entity_schema=None, schema=None, **kwargs):
        super().__init__(
                         cleaner = cleaner,
                         query_params=query_params,
                         entity_schema = entity_schema,
                         schema = schema,
                        **kwargs)
    

if __name__ == "__main__":
    recorder = EODSecurityPriceRecorder(
        cleaner = EODPriceCleaner(),
        entity_schema = EODUSStockBasics,
        schema = EODUSStock1DPrice,
        exchange = "US"
    )
    recorder.run()
    print("done")
