import os 
from pathlib import Path 
import datetime
# PATH
HOME_PATH = os.path.join(Path.home(), "tiger_quant")
DATA_PATH = "/Volumes/Quant_Disk/data/"
os.makedirs(DATA_PATH, exist_ok=True)  # 确保 data 文件夹存在
DB_PATH = "sqlite:////Volumes/Quant_Disk/data/{}.db?check_same_thread=False"

# DB_PATH = "duckdb:////Volumes/Quant_Disk/data/{}.duckdb"


# LOG 
LOG_LEVEL = "DEBUG"
# LOG_DIR = os.path.join(HOME_PATH, "log")
CODE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(CODE_DIR, "log")

# 如果日志文件夹不存在，则创建
os.makedirs(LOG_DIR, exist_ok=True)

# CSV PATH 
CSV_PATH = os.path.join(HOME_PATH, "csv")

# CRON PATH
EDGAR_US_STOCK_CODES_RECORDER_PATH = os.path.join(HOME_PATH, "DataAPI/edgar/recorder/edgar_us_stock_codes_recorder.py")


# .env
EODHD_TOKEN_PARAM = "api_token"
FMP_TOKEN_PARAM = "apikey"
QUANDL_TOKEN_PARAM = "api_key"
SIMFIN_TOKEN_PARAM = "api_key"


# HANDLE
NONE_VALUE = ["-", ]


# REQUEST 
CONN_TIMEOUT = 3
READ_TIMEOUT = 3
PROXY = None

# MULTIPROCESSING 
PRODUCER_NO = 1
CONSUMER_NO = 5


# API 
    # EOD

EOD_TEST = "https://eodhd.com/api/eod/MCD.US?api_token=62516a7aea19f0.48231987"
EOD_BASE_URL= "https://eodhistoricaldata.com/api"
EOD_API_KEY= "62516a7aea19f0.48231987"
EOD_API_DEMO = "demo"


# SIMFIN
SIMFIN_API_KEY = "gBerkHb3R1u9yrKJWpBcEkzSYyZn7uGG"

EXPIRE_AFTER = datetime.timedelta(days=1)
DEFAULT_INTERVAL = 300 

AUTO_REGISTER_SCHEMA = True
AUTO_CREATE_TABLES = True