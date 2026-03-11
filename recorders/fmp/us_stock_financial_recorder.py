
# from recorder import RecorderBase, ListRecorder
# from domains.fmp.financial_statement.cashflow_statment import FMPUSStock1YCashflowStatemet, FMPUSStock1QCashflowStatemet
# from domains.fmp.financial_ratios.key_metrics import FMPUSStock1YKeyMetrics
# from domains.edgar.us_stock_codes import EDGARUSStockCodes
# from utils.data_converter import DataConverter 

# class FMPSecurityRecorder(RecorderBase):
#     base_url = "https://financialmodelingprep.com/api/v3"
#     api_token = "7316b2356eeb0fb282964d2a5e9c96c3"
#     token_param_name = "apikey"

# class FMPSecurityListRecorder(ListRecorder):
#     base_url = ["https://financialmodelingprep.com/api/v3"]
#     api_token = "7316b2356eeb0fb282964d2a5e9c96c3"
#     token_param_name = "apikey"

# class CleanerBase:
#     published_date_field = "fillingDate"
#     def clean(self, data, **kwargs):
#         exchange = kwargs.get("exchange")
#         id_set = set()
#         new_data = []
#         for d in data:
#             id = DataConverter.generate_id(d["symbol"], d["date"])
#             if id not in id_set:
#                 id_set.add(id)
#                 d["id"] = id
#                 d["code"] = kwargs.get("code")
                
#                 new_data.append(d)
#         return new_data
   

# class ListStartCleaner:
#     published_date_field = "fillingDate"
#     def clean(self, data, **kwargs):
#         exchange = kwargs.get("exchange")
#         id_set = set()
#         new_data = []
#         global_data = {}
#         for d in data:
#             id = f"{d["symbol"]}_{d["date"]}"
#             if id not in id_set:
#                 id_set.add(id)
#                 d["id"] = id
#                 d["code"] = kwargs.get("code")
               
#                 new_data.append(d)
#         return new_data, global_data
    
# class ListCleaner:
#     def clean(self, data, **kwargs):
#         global_data = kwargs.get("global_data")
#         id_set = set()
#         new_data = []
#         for d in data:
#             id = f"{d["symbol"]}_{d["date"]}"
#             if id not in id_set:
#                 id_set.add(id)
#                 d["id"] = id
#                 d["code"] = kwargs.get("code")
                
#                 new_data.append(d)
#                 print(new_data)
#         return new_data, global_data

# class FMPUSStock1YCashflowStatementRecorder(FMPSecurityRecorder):
#     end_point = "cash-flow-statement/{}"
#     exchange = "us_stock"
#     params = {"period": "annual"}
#     schema = FMPUSStock1YCashflowStatemet
#     entity_schema = EDGARUSStockCodes
#     cleaner = CleanerBase

# class FMPUSStock1YCashflowStatementRecorder(FMPSecurityRecorder):
#     end_point = "cash-flow-statement/{}"
#     exchange = "us_stock"
#     params = {"period": "quarter"}
#     schema = FMPUSStock1QCashflowStatemet
#     entity_schema = EDGARUSStockCodes
#     cleaner = CleanerBase


# class FMPUSStockRatioRecorder(FMPSecurityListRecorder):
#     end_point = ["cash-flow-statement/{}", "key-metrics/{}"]
#     exchange = "us_stock"
#     schema = [FMPUSStock1YCashflowStatemet, FMPUSStock1YKeyMetrics]
#     entity_schema = EDGARUSStockCodes
#     cleaner = [ListStartCleaner, ListCleaner]

# if __name__ == "__main__":
#     # FMPUSStock1YCashflowStatementRecorder(0).run()
#     FMPUSStockRatioRecorder(0).run()