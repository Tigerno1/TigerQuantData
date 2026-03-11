from sys import path 
from os import path as os_path 
path.append((os_path.abspath(os_path.dirname(os_path.dirname(os_path.dirname(__file__))))))
from typing import Union
from tiger_api.cleaners.cleaner import Cleaner
from domains.eod.tickers_list import (
    EODUSStockBasics,
    EODUSPreferedStockBasics,
    EODUSFundBasics,
    EODUSMutualFundBasics,
    EODUSETFBasics,
    EODUSETCBasics,
    EODUSUnitBasics,
    EODUSNoteBasics,
    EODUSBondBasics,
    EODUSCEFBasics
)
from conf import EOD_API_DEMO, EOD_BASE_URL, EOD_API_KEY
from tiger_api.recorders.recorder import ListRecorder
from logger import get_logger

logger = get_logger(__name__)

# Map sections to corresponding model classes
us_schema_map = {
    "common_stocks": EODUSStockBasics,
    "funds": EODUSFundBasics,
    "mutual_funds": EODUSMutualFundBasics,
    "etfs": EODUSETFBasics,
    "etcs": EODUSETCBasics,
    "units": EODUSUnitBasics,
    "preferred_stocks": EODUSPreferedStockBasics,
    "notes": EODUSNoteBasics,
    "bonds": EODUSBondBasics,
    "cef": EODUSCEFBasics
}

class EODSecurityDataMultiCleaner(Cleaner):
    id_fields = ["Code", "Exchange", "delisted"]
    sections = {
        "common_stocks": ["Common Stock"],
        "funds": ["FUND"],
        "mutual_funds": ["Mutual Fund"],
        "etfs": ["ETF"],
        "etcs": ["ETC"],
        "units": ["Unit"],
        "preferred_stocks": ["Preferred Stock"],
        "notes": ["Note", "Notes", "ETN"],
        "bonds": ["Bond", "BOND"],
        "cef": ["CEF"]
    }

    def __init__(self, sections: dict = None, enabled=True):
        super().__init__(enabled)
        self.sections = sections or self.sections

    def clean(self, data: Union[dict, list], **kwargs) -> dict:
        cleaned_data_by_section = {key: [] for key in self.sections.keys()}
        delisted = kwargs.get("delisted", 0)
        exchange = kwargs.get("exchange")
        
        for security in data:
            section = self.get_section_by_type(security['Type'])
            if section:
                # security["symbol"] = f"{security['Code']}.{exchange}"
                security["delisted"] = delisted
                security["Exchange"] = security.get("Exchange") or exchange
                cleaned_security = self.clean_dict_data(security)
                cleaned_data_by_section[section].append(cleaned_security)
            else:
                logger.warning(f"Unrecognized security type: {security['Type']}, data: {security}")
        return cleaned_data_by_section
    
    def get_section_by_type(self, security_type: str) -> str:
        for section, types in self.sections.items():
            if security_type in types:
                return section
        return None

class EODSecurityListRecorder(ListRecorder):
    base_url = EOD_BASE_URL
    api_token = EOD_API_KEY
    endpoint = "exchange-symbol-list/{symbol}"
    params = {"fmt": "json"}
    
    def __init__(self, cleaner, schema_map, exchange, query_parms=None):
        super().__init__(cleaner, schema_map)
        self.exchange = exchange 
        self.query_params = query_parms
    
    def run(self):
        try:
            
            url, params = self.build_url(self.exchange)
            for delisted in [0, 1]:
                if delisted: 
                    params["delisted"] = delisted
                data = self.get_data(url, params)
                data = self.clean_data(data, delisted=delisted, exchange=self.exchange)
                data = self.save_data([data])

        except Exception as e:
            logger.error(f"Error during run in {self.exchange}: {e}")

        print("Done")

if __name__ == "__main__":
    # Example data input
    eod_us_security_list_recorder = EODSecurityListRecorder(
        cleaner = EODSecurityDataMultiCleaner(),
        schema_map = us_schema_map,
        exchange = "US"
        )
    eod_us_security_list_recorder.run()
