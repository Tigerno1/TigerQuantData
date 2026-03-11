import json
import websocket
from datetime import datetime

from utils.data_converter import DataConverter
from utils.time_converter import TimeConverter
from  tiger_api.recorders.recorder import Recorder 
from tiger_api.cleaners.cleaner import Cleaner 
from domains.eod.prices import EODUSStock1MinRealTime
from domains.eod.tickers_list import EODUSStockBasics



class EODRealTimeCleaner(Cleaner):
    def __init__(self, enabled=True):
        super().__init__(enabled)

    def clean(self, data):
        date = TimeConverter(data["timestamp"])
        date_ = DataConverter.generate_date_(date, "US")
        code = data["code"]
        
        cleaned_data = {
            "id": DataConverter.generate_id(code, date),
            "code": code,
            "date": date_,
            "timestamp": data["timestamp"],
            "open": data["open"],
            "high": data["high"],
            "low": data["low"],
            "close": data["close"],
            "volume": data["volume"],
            "adjusted_close": data["previousClose"],
            "change": data["change"],
            "change_p": data["change_p"]
        }

        return cleaned_data


class EODRealTimeRecorder(Recorder):
    params = {"fmt": "json"}
    base_url = "https://eodhd.com/api/"
    endpoint = "real-time/{symbol}"
    api_token = "62516a7aea19f0.48231987"

    def __init__(self, cleaner, query_params=None, entity_schema=None, schema=None, **kwargs):
        super().__init__(
                         cleaner = cleaner,
                         query_params=query_params,
                         entity_schema = entity_schema,
                         schema = schema,
                        **kwargs)
        

if __name__ == "__main__":
    recorder = EODRealTimeRecorder(
        cleaner = EODRealTimeCleaner(),
        entity_schema = EODUSStockBasics,
        schema = EODUSStock1MinRealTime,
        exchange = "US"
    )
    recorder.run()
    print("done")