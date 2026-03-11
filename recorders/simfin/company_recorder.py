from tiger_api.recorders.recorder import ExchangeRecorder
from tiger_api.conf import SIMFIN_API_KEY

import simfin as sf 


class SIMCompanyRecorder(ExchangeRecorder):

    def __init__(self, exchange: str, **kwargs):
        super().__init__(exchange=exchange, **kwargs)
        sf.set_api_key(SIMFIN_API_KEY)
        sf.set_data_dir('~/simfin_data/')  

    def get_data(self):
        return sf.load_companies(market='us')