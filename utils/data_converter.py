import hashlib
from datetime import datetime
from typing import Union
import re

from tiger_api.utils.time_converter import TimeConverter

class DataConverter:
    """
    A utility class for cleaning and processing dictionary data.
    """

    @staticmethod
    def generate_id(*args) -> str:
        if any(arg is None for arg in args):
            raise ValueError(f"generate_id() received None in arguments: {args}")
        seed = "".join(str(arg) for arg in args)
        return hashlib.md5(seed.encode('utf-8')).hexdigest()

    @staticmethod
    def generate_date_(
        time,
        exchange,
        *,
        as_datetime: bool = False,
    ):
        tc = TimeConverter(exchange)
        if as_datetime:
            return tc.to_utc(time, src="exchange")
        else:
            return tc.to_date(time)
        

    @staticmethod
    def generate_date_str(
        time, 
        exchange,
        *,
        as_datetime: bool = False,
    ):
        tc = TimeConverter(exchange)
        if as_datetime:
            fmt = "%Y-%m-%dT%H:%M:%SZ"
            dt = tc.to_utc(time, src="exchange")
            return dt.strftime(fmt)
        else:
            fmt = "%Y-%m-%d"
            date = tc.to_date(time)
            return date.strftime(fmt)

    @staticmethod
    def convert_timestamp(value: str, input_format: str, output_format: str) -> str:
        if value:
            try:
                parsed_time = datetime.strptime(value, input_format)
                return parsed_time.isoformat() if output_format == "iso" else parsed_time.strftime(output_format)
            except ValueError:
                return None
        return None

    @staticmethod
    def convert_date(date, exchange=None):
        if date:
            try:
                return TimeConverter(exchange).to_date(date)
            except ValueError:
                return None
        return None

    @staticmethod
    def convert_datetime(value: str, exchange):
        if value:
            try:
                return TimeConverter(exchange).to_utc(value, src='exchange')
            except ValueError:
                return None
        return None

    @staticmethod
    def string_to_double(value: str) -> float:
        try:
            return float(value)
        except (ValueError, TypeError):
            return None

    @staticmethod
    def generate_utcnow():
        return TimeConverter("UTC").to_utc(src='utc')
    
    @staticmethod
    def to_lowercase_hyphen(text: str) -> str:
        # 移动前缀数字到末尾
        match = re.match(r'^(\d+)(.*)', text)
        if match:
            prefix_digits, rest = match.groups()
            text = rest + '_' + prefix_digits

        # 原始逻辑：驼峰转 snake_case 并转小写
        s1 = re.sub(r'(.)([A-Z][a-z]+)', r'\1_\2', text)
        snake = re.sub(r'([a-z0-9])([A-Z])', r'\1_\2', s1).lower().replace(" ", "_")
        return snake

# Simple test
if __name__ == "__main__":
    print(DataConverter.generate_date_("1980-12-12", "US"))