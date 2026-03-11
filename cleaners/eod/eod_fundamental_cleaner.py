from tiger_api.cleaners.cleaner import Cleaner, MultiListCleaner, MultiDictCleaner, AggregatePipline, FormatApplier, RuleApplier
from tiger_api.utils.data_converter import DataConverter
import copy 

trend_earning_format_applier = FormatApplier(
    float_fields=[
    "growth", "earningsEstimateAvg", "earningsEstimateLow", "earningsEstimateHigh",
    "earningsEstimateYearAgoEps", "earningsEstimateNumberOfAnalysts", 
    "earningsEstimateGrowth", "revenueEstimateAvg", "revenueEstimateLow",
    "revenueEstimateHigh", "revenueEstimateNumberOfAnalysts", "revenueEstimateGrowth",
    "epsTrendCurrent", "epsTrend7daysAgo", "epsTrend30daysAgo", "epsTrend60daysAgo",
    "epsTrend90daysAgo", "epsRevisionsUpLast7days", "epsRevisionsUpLast30days",
    "epsRevisionsDownLast7days", "epsRevisionsDownLast30days"
    ]
)
balance_sheet_rule_applier = RuleApplier(
    rename_fields={
    "totalLiab": "total_liabilities",
    "deferredLongTermLiab": "deferred_long_term_liabilities",
    "otherCurrentLiab": "other_current_liabilities",
    "otherLiab": "other_liabilities",
    "goodWill": "goodwill",
    "noncontrollingInterestInConsolidatedEntity": "noncontrolling_interest",
    "temporaryEquityRedeemableNoncontrollingInterests": "redeemable_noncontrolling_interest",
    "nonCurrrentAssetsOther": "noncurrent_assets_other",  # 拼写错误修正：Currrent → Current
    "nonCurrentAssetsTotal": "noncurrent_assets_total",
    "nonCurrentLiabilitiesOther": "noncurrent_liabilities_other",
    "nonCurrentLiabilitiesTotal": "noncurrent_liabilities_total"
    }
)

balance_sheet_format_applier = FormatApplier(
    float_fields=[
        "totalAssets", "otherCurrentAssets", "totalLiab", "totalStockholderEquity",
        "otherCurrentLiab", "commonStock", "retainedEarnings", "otherLiab",
        "otherAssets", "cash", "cashAndEquivalents", "totalCurrentLiabilities",
        "currentDeferredRevenue", "netDebt", "shortTermDebt", "shortLongTermDebt",
        "shortLongTermDebtTotal", "otherStockholderEquity", "propertyPlantEquipment",
        "totalCurrentAssets", "longTermInvestments", "netTangibleAssets",
        "shortTermInvestments", "netReceivables", "longTermDebt", "inventory",
        "accountsPayable", "accumulatedOtherComprehensiveIncome",
        "commonStockTotalEquity", "retainedEarningsTotalEquity",
        "nonCurrrentAssetsOther", "nonCurrentAssetsTotal", "longTermDebtTotal",
        "nonCurrentLiabilitiesOther", "nonCurrentLiabilitiesTotal",
        "liabilitiesAndStockholdersEquity", "cashAndShortTermInvestments",
        "propertyPlantAndEquipmentNet", "netWorkingCapital",
        "netInvestedCapital", "commonStockSharesOutstanding"
    ]
)

income_statement_format_applier = FormatApplier(
    float_fields=[
    "researchDevelopment", "effectOfAccountingCharges", "incomeBeforeTax", 
    "minorityInterest", "netIncome", "sellingGeneralAdministrative",
    "sellingAndMarketingExpenses", "grossProfit", "reconciledDepreciation",
    "ebit", "ebitda", "depreciationAndAmortization", "nonOperatingIncomeNetOther",
    "operatingIncome", "otherOperatingExpenses", "interestExpense", "taxProvision",
    "interestIncome", "netInterestIncome", "extraordinaryItems", "nonRecurring",
    "otherItems", "incomeTaxExpense", "totalRevenue", "totalOperatingExpenses",
    "costOfRevenue", "totalOtherIncomeExpenseNet", "discontinuedOperations",
    "netIncomeFromContinuingOps", "netIncomeApplicableToCommonShares",
    "preferredStockAndOtherAdjustments"
])

income_statement_rule_applier = RuleApplier(
    rename_fields={
    "netIncomeFromContinuingOps": "net_income_from_continuing_ops",
    }
)

cashflow_statement_float_applier = FormatApplier(float_fields = [
    "investments", "changeToLiabilities", "totalCashflowsFromInvestingActivities",
    "netBorrowings", "totalCashFromFinancingActivities", "changeToOperatingActivities",
    "netIncome", "changeInCash", "beginPeriodCashFlow", "endPeriodCashFlow",
    "totalCashFromOperatingActivities", "issuanceOfCapitalStock", "depreciation",
    "otherCashflowsFromInvestingActivities", "dividendsPaid", "changeToInventory",
    "changeToAccountReceivables", "salePurchaseOfStock", "otherCashflowsFromFinancingActivities",
    "changeToNetincome", "capitalExpenditures", "changeReceivables", "cashFlowsOtherOperating",
    "exchangeRateChanges", "cashAndCashEquivalentsChanges", "changeInWorkingCapital",
    "stockBasedCompensation", "otherNonCashItems", "freeCashFlow"
])

cashflow_statement_rule_applier = RuleApplier(
    rename_fields={
    "changeToNetincome": "change_to_net_income",
    "otherNonCashItems": "other_noncash_items"
    }
)




class EODFundamentalGeneralCleaner(Cleaner):
    code_field = "Code"
    date_field = "IPODate"
    id_fields = ["Code"]

    def clean(self, data: dict) -> dict:
        if not self.enabled or "General" not in data:
            self.logger.warning("Missing 'General' section or cleaner disabled.")
            return {}

        general_data = data.get("General", {})
        self.context.update({"code": general_data.get("Code", ""),})
        self.context.update({"update_at": general_data.get("UpdatedAt", "")})
        cleaned_general = self.clean_dict_data(general_data)

        id = cleaned_general.get("id")
        if not id:
            self.logger.warning("Missing 'id' in cleaned_general.")
            return {}

        address_raw = general_data.pop("AddressData", {}) or {}
        listings_raw = general_data.pop("Listings", {}) or {}
        officers_raw = general_data.pop("Officers", {}) or {}

        if not isinstance(listings_raw, dict):
            listings_raw = {}
        if not isinstance(officers_raw, dict):
            officers_raw = {}
        address_data = {
            'id': id,
            'street': address_raw.get('Street'),
            'city': address_raw.get('City'),
            'state': address_raw.get('State'),
            'country': address_raw.get('Country'),
            'zip': address_raw.get('ZIP'),
            'main_id': id,
        }

        listings_data = []
        for item in listings_raw.values():
            try:
                listings_data.append({
                    'id': DataConverter.generate_id(item.get("Code"), item.get("Exchange"), item.get("Name")),
                    'code': item.get("Code"),
                    'exchange': item.get("Exchange"),
                    'name': item.get("Name"),
                    'main_id': id,
                })
            except Exception as e:
                self.logger.warning(f"Skipping invalid listing entry: {e}")

        officers_data = []
        for item in officers_raw.values():
            try:
                officers_data.append({
                    'id': DataConverter.generate_id(item.get("Name"), item.get("Title"), item.get("YearBorn")),
                    'name': item.get("Name"),
                    'title': item.get("Title"),
                    'year_born': item.get("YearBorn"),
                    'main_id': id,
                })
            except Exception as e:
                self.logger.warning(f"Skipping invalid officer entry: {e}")

        return {
            "general": cleaned_general,
            "address_data": address_data,
            "listings": listings_data,
            "officers": officers_data,
        }


class EODFundamentalDictMultiCleaner(MultiDictCleaner):
    sections = {
        "highlights": ["Highlights"],
        "valuation": ["Valuation"],
        "shares_stats": ["SharesStats"],
        "technicals": ["Technicals"],
        "analyst_ratings": ["AnalystRatings"]
    }

    def __init__(self, sections: dict = None, enabled=True):
        super().__init__(sections or self.sections, enabled)

    def clean(self, data: dict) -> dict:
        code=self.context.get_code()
        date = self.context.get("update_at")
        exchange = self.context.get_exchange()
        date_ = DataConverter.generate_date_(date, exchange)
        id_ = DataConverter.generate_id(code, date)
        # 更新上下文，供 super().clean 使用
        context = {
            "code": code,
            "date_": date_,
            "id": id_,
        }
        cleaned_data = super().clean(data, context=context)

        return cleaned_data


class EODFundamentalSplitsDividendsCleaner(Cleaner):

    def __init__(self, enabled=True):
        super().__init__(enabled)

    def clean(self, data: dict) -> dict:
        if not self.enabled:
            return data

        splits_dividends_data = data.pop("SplitsDividends", {})
        if not splits_dividends_data or "DividendDate" not in splits_dividends_data:
            return {}  # 没有有效的 DividendDate，跳过处理
        code = self.context.get_code()
        date = splits_dividends_data.get("DividendDate")
        if not date:
             return {}
        exchange = self.context.get_exchange()
        date_ = DataConverter.generate_date_(date, exchange)
        id_ = DataConverter.generate_id(code, date)

        context = {
            "code": code,
            "date_": date_,
            "id": id_,
            "exchange": exchange
        }

        cleaned_data = self.clean_dict_data(splits_dividends_data, context=context)

        dividends_data = [
            {
                'id': DataConverter.generate_id(year_data['Year'], year_data['Count']),
                'year': year_data['Year'],
                'count': year_data['Count'],
                'main_id': id_
            }
            for year_data in splits_dividends_data.pop("NumberDividendsByYear", {}).values()
        ]

        return {
            "splits_dividends": cleaned_data,
            "number_dividends_by_year": dividends_data
        }

       


class EODFundamentalESGScoresCleaner(Cleaner):
    date_field = "RatingDate"
    id_fields = ["code", "RatingDate"]

    def __init__(self, enabled=True):
        super().__init__(enabled)

    def clean(self, data: dict) -> dict:
        if not self.enabled:
            return data
        esg_scores_data = data.pop("ESGScores", {})
        
        cleaned_data = self.clean_dict_data(esg_scores_data)

        activities_involvement_list = [
            {
                'id': DataConverter.generate_id(activity_data['Activity'], activity_data["Involvement"]),
                'activity': activity_data.get('Activity'),
                'involvement': activity_data.get('Involvement'),
                'main_id': cleaned_data['id'],
            }
            for activity_data in esg_scores_data.pop("ActivitiesInvolvement", {}).values()
        ]

        return {
            "esg_scores": cleaned_data,
            "activities_involvement": activities_involvement_list
        }


class EODFundamentalListMultiCleaner(MultiListCleaner):
    date_field = "date"
    id_fields = ["code", "date"]
    sections = {
        "institutions_holders": ["Holders", "Institutions"],
        "funds_holders": ["Holders", "Funds"],
        "insider_transactions": ["InsiderTransactions"],
        "annual_earnings": ["Earnings", "Annual"]
    }

    def __init__(self, sections: dict = None, enabled=True):
        super().__init__(sections or self.sections, enabled)

    def clean(self, data: dict) -> dict:
        return super().clean(data)
    
class EODFundamentalTrendEarningsCleaner(Cleaner):
    date_field = "date"
    id_fields = ["code", "date"]
    format_applier =trend_earning_format_applier

    def __init__(self, enabled=True):
        super().__init__(enabled)

    def clean(self, data: dict) -> dict:
        data = data.get("Earnings", {})
        if not data or "Trend" not in data:
            self.logger.warning("Missing 'Earnings' or 'Trend' section in data.")
            return {}
        cleaned_data = self.clean_list_data(data)
        return {"trend_earnings": cleaned_data}
    
class EODFundamentalOutstandingShareMultiCleaner(MultiListCleaner):
    date_field = "dateFormatted"
    id_fields = ["code", "dateFormatted"]
    sections = {
        "q_outstanding_shares": ["outstandingShares", "annual"],
        "y_outstanding_shares": ["outstandingShares", "quarterly"],
    }

    def __init__(self, sections: dict = None, enabled=True):
        super().__init__(sections or self.sections, enabled)

    def clean(self, data: dict) -> dict:
        return super().clean(data)


class EODFundamentalHistoryEarningsCleaner(Cleaner):
    date_field = "reportDate"
    id_fields = ["code", "date"]

    def __init__(self, enabled=True):
        super().__init__(enabled)

    def clean(self, data: dict) -> dict:
        if not self.enabled:
            return data
        if "Earnings" not in data:
           return {}
        earnings_data = data["Earnings"]
        if not self.validate(earnings_data.get("History")):
            return {}

        history_earnings_data = earnings_data.get("History")
        
        cleaned_data = self.clean_list_data(history_earnings_data)
        return {"history_earnings": cleaned_data}


class EODFundamentalFinancialReportMultiCleaner(MultiListCleaner):
    date_field = "filing_date"
    id_fields = ["code", "date"]
    sections = {
        "q_balance_sheet": ["Financials", "Balance_Sheet", "quarterly"],
        "y_balance_sheet": ["Financials", "Balance_Sheet", "yearly"],
        "q_income_statement": ["Financials", "Income_Statement", "quarterly"],
        "y_income_statement": ["Financials", "Income_Statement", "yearly"],
        "q_cashflow_statement": ["Financials", "Cash_Flow", "quarterly"],
        "y_cashflow_statement": ["Financials", "Cash_Flow", "yearly"]
    }
    format_applier_map = {
        "q_balance_sheet": balance_sheet_format_applier,
        "y_balance_sheet": balance_sheet_format_applier,
        "q_income_statement": income_statement_format_applier,
        "y_income_statement": income_statement_format_applier,
        "q_cashflow_statement": cashflow_statement_float_applier,
        "y_cashflow_statement": cashflow_statement_float_applier,
    }

    rule_applier_map = {
        "q_balance_sheet": balance_sheet_rule_applier,
        "y_balance_sheet": balance_sheet_rule_applier,
        "q_income_statement": income_statement_rule_applier,
        "y_income_statement": income_statement_rule_applier,
        "q_cashflow_statement": cashflow_statement_rule_applier,
        "y_cashflow_statement": cashflow_statement_rule_applier,
    }

    def __init__(self, sections: dict = None, enabled=True):
        super().__init__(sections or self.sections, enabled)

    def clean(self, data: dict) -> dict:
        return super().clean(data)




eod_fundamental_pipeline = AggregatePipline(cleaners=[
    EODFundamentalGeneralCleaner(),
    EODFundamentalDictMultiCleaner(),
    EODFundamentalOutstandingShareMultiCleaner(),
    EODFundamentalListMultiCleaner(),
    EODFundamentalESGScoresCleaner(),
    EODFundamentalHistoryEarningsCleaner(),
    EODFundamentalTrendEarningsCleaner(),
    EODFundamentalSplitsDividendsCleaner(),
    EODFundamentalFinancialReportMultiCleaner(),
]
)

