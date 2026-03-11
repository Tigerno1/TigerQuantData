from datetime import datetime

from utils.data_converter import DataConverter
from  tiger_api.recorders.recorder import Recorder 
from tiger_api.cleaners.cleaner import Cleaner 
from domains.eod.prices import EODUSStock1MinIntraday, EODUSStock1HIntraday, EODUSStock5MinIntraday
from domains.eod.tickers_list import EODUSStockBasics


class EODIntraDayCleaner(Cleaner):
    def __init__(self, enabled=True):
        super().__init__(enabled)

    def clean(self, data):
        cleaned_data = []
        for dict_ in data:
            timestamp = dict_.get("timestamp")
            if not timestamp:
                continue
            date_ = datetime.fromtimestamp(timestamp)
            code = self.context.get("symbol").split(".")[0]
            self.context.update({"code": code})
            
            cleaned_dict = {
                "id": DataConverter.generate_id(code, date_),
                "code": code,
                "date_": date_,
                "timestamp": timestamp,
                "open": dict_["open"],
                "high": dict_["high"],
                "low": dict_["low"],
                "close": dict_["close"],
                "volume": dict_["volume"],
            }
        cleaned_data.append(cleaned_dict)
        return cleaned_data


class EODRealTimeRecorder(Recorder):
    params = {"fmt": "json"}
    base_url = "https://eodhd.com/api/"
    endpoint = "intraday/{symbol}"
    api_token = "demo"

    def __init__(self, cleaner, query_params=None, entity_schema=None, schema=None, **kwargs):
        super().__init__(
                         cleaner = cleaner,
                         query_params=query_params,
                         entity_schema = entity_schema,
                         schema = schema,
                        **kwargs)
        

if __name__ == "__main__":
    eod_us_stock_1min_recorder = EODRealTimeRecorder(
        cleaner = EODIntraDayCleaner(),
        query_params={"interval": "1m"},
        entity_schema = EODUSStockBasics,
        schema = EODUSStock1MinIntraday,
        exchange = "US",
    )
    eod_us_stock_1min_recorder.run()
    print("done")