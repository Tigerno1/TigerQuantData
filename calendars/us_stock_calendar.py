from datetime import date, time, timedelta
from dateutil.easter import easter  # 使用 dateutil 计算复活节
from holidays import HolidayBase, MON, THU, SAT, SUN


class USStockMarketHolidays(HolidayBase):
    def _populate(self, year):
        # 元旦 (New Year’s Day)
        new_year = date(year, 1, 1)
        if new_year.weekday() == SAT:
            self[new_year - timedelta(days=1)] = "New Year's Day (Observed)"
        elif new_year.weekday() == SUN:
            self[new_year + timedelta(days=1)] = "New Year's Day (Observed)"
        else:
            self[new_year] = "New Year's Day"

        # 马丁路德金纪念日 (Martin Luther King Jr. Day)
        self[date(year, 1, 15) + timedelta((MON - date(year, 1, 15).weekday()) % 7)] = "Martin Luther King Jr. Day"

        # 总统日 (Washington's Birthday)
        self[date(year, 2, 15) + timedelta((MON - date(year, 2, 15).weekday()) % 7)] = "Washington's Birthday"

        # 耶稣受难日 (Good Friday)
        easter_sunday = easter(year)
        good_friday = easter_sunday - timedelta(days=2)
        self[good_friday] = "Good Friday"

        # 阵亡将士纪念日 (Memorial Day)
        last_may_day = date(year, 5, 31)
        self[last_may_day - timedelta((last_may_day.weekday() - MON) % 7)] = "Memorial Day"

        # 独立日 (Independence Day)
        independence_day = date(year, 7, 4)
        if independence_day.weekday() == SAT:
            self[independence_day - timedelta(days=1)] = "Independence Day (Observed)"
        elif independence_day.weekday() == SUN:
            self[independence_day + timedelta(days=1)] = "Independence Day (Observed)"
        else:
            self[independence_day] = "Independence Day"

        # 劳工节 (Labor Day)
        first_september_day = date(year, 9, 1)
        self[first_september_day + timedelta((MON - first_september_day.weekday()) % 7)] = "Labor Day"

        # 感恩节 (Thanksgiving Day)
        fourth_thursday_nov = date(year, 11, 1) + timedelta((THU - date(year, 11, 1).weekday()) % 7 + 21)
        self[fourth_thursday_nov] = "Thanksgiving Day"

        # 感恩节次日提前闭市 (Day After Thanksgiving)
        self[fourth_thursday_nov + timedelta(days=1)] = "Day After Thanksgiving (Early Closure)"

        # 圣诞节前一天提前闭市 (Christmas Eve)
        christmas_eve = date(year, 12, 24)
        if christmas_eve.weekday() not in (SAT, SUN):
            self[christmas_eve] = "Christmas Eve (Early Closure)"

        # 圣诞节 (Christmas Day)
        christmas = date(year, 12, 25)
        if christmas.weekday() == SAT:
            self[christmas - timedelta(days=1)] = "Christmas Day (Observed)"
        elif christmas.weekday() == SUN:
            self[christmas + timedelta(days=1)] = "Christmas Day (Observed)"
        else:
            self[christmas] = "Christmas Day"

        # 独立日前一天提前闭市 (Day Before Independence Day)
        independence_day_eve = date(year, 7, 3)
        if independence_day_eve.weekday() not in (SAT, SUN):
            self[independence_day_eve] = "Day Before Independence Day (Early Closure)"

    def is_trading_day(self, date_to_check):
        """
        判断给定日期是否为交易日。
        包含正常交易日和提前闭市日，剔除周末和全日闭市假期。
        """
        # 周末不是交易日
        if date_to_check.weekday() in (SAT, SUN):
            return False

        # 检查假期，提前闭市也算交易日
        holiday_name = self.get(date_to_check)
        if holiday_name:
            if "Early Closure" in holiday_name and "Observed" not in holiday_name:
                return True
            return False

        return True

    def is_trading_time(self, date_to_check, time_to_check):
        """
        判断给定日期和时间是否在交易时间内。
        考虑提前闭市的情况。
        """
        # 检查是否为交易日
        if not self.is_trading_day(date_to_check):
            return False

        # 判断是否提前闭市
        holiday_name = self.get(date_to_check)
        if holiday_name and "Early Closure" in holiday_name:
            # 提前闭市时间为下午 1 点
            market_close_time = time(13, 0)
        else:
            # 正常闭市时间为下午 4 点
            market_close_time = time(16, 0)

        # 正常开市时间为上午 9:30
        market_open_time = time(9, 30)

        # 检查时间是否在交易时间范围内
        return market_open_time <= time_to_check <= market_close_time


# 示例用法
us_stock_holidays = USStockMarketHolidays()

# 检查交易日
date_to_check = date(2026, 12, 24)  # 提前闭市日
time_to_check = time(12, 0)  # 下午 2 点（超出提前闭市时间）

print(f"Is {date_to_check} a trading day? {us_stock_holidays.is_trading_day(date_to_check)}")
print(f"Is {time_to_check} on {date_to_check} within trading hours? {us_stock_holidays.is_trading_time(date_to_check, time_to_check)}")
