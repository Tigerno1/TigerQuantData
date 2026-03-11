
from tiger_api.domains.eod.us.stock.base import (
    EODUSStockBasics, 
    EODUSStock1DGeneral,
    EODUSStockAddressData, 
    EODUSStockListings, 
    EODUSStockOfficers,
    EODUSStock1DHighlights,
    EODUSStock1DValuation,
    EODUSStock1DShareStats,
    EODUSStock1DTechnicals,
    EODUSStock1DSplitsDividends,
    EODUSStockNumberDividendsByYear,
    EODUSStock1DAnalystRatings,
    EODUSStock1DFundsHolders,
    EODUSStock1DInstitutionsHolders,
    EODUSStock1DInsiderTransactions,
    EODUSStockActivitiesInvolvement,
    EODUSStock1DESGScores,
    EODUSStock1QOutstandingShares, 
    EODUSStock1YOutstandingShares,
    EODUSStock1DAnnualEarnings,
    EODUSStock1DHistoryEarnings,
    EODUSStock1DTrendEarnings,
    EODUSStock1QBalanceSheet, 
    EODUSStock1YBalanceSheet,
    EODUSStock1QIncomeStatement, 
    EODUSStock1YIncomeStatement,
    EODUSStock1QCashflowStatement, 
    EODUSStock1YCashflowStatement
)
from tiger_api.recorders.recorder import ListRecorder
from tiger_api.cleaners.eod.eod_fundamental_cleaner import eod_fundamental_pipeline
from tiger_api.conf import EOD_API_KEY, EOD_BASE_URL, EOD_API_DEMO


# 创建数据名称与类的映射
us_stock_data_schema_map = {
    "general": EODUSStock1DGeneral,
    "address_data": EODUSStockAddressData,
    "listings": EODUSStockListings,
    "officers": EODUSStockOfficers,
    "highlights": EODUSStock1DHighlights,
    "valuation": EODUSStock1DValuation,
    "share_stats": EODUSStock1DShareStats,
    "technicals": EODUSStock1DTechnicals,   
    "splits_dividends": EODUSStock1DSplitsDividends,
    "number_dividends_by_year": EODUSStockNumberDividendsByYear,
    "analyst_ratings": EODUSStock1DAnalystRatings,
    "funds_holders": EODUSStock1DFundsHolders,
    "institutions_holders": EODUSStock1DInstitutionsHolders,
    "insider_transactions": EODUSStock1DInsiderTransactions,
    "activities_involvement": EODUSStockActivitiesInvolvement,
    "esg_scores": EODUSStock1DESGScores,
    "q_outstanding_shares": EODUSStock1QOutstandingShares,
    "y_outstanding_shares": EODUSStock1YOutstandingShares,
    "annual_earnings": EODUSStock1DAnnualEarnings,
    "history_earnings": EODUSStock1DHistoryEarnings,
    "trend_earnings": EODUSStock1DTrendEarnings,
    "q_balance_sheet": EODUSStock1QBalanceSheet,
    "y_balance_sheet": EODUSStock1YBalanceSheet,
    "q_income_statement": EODUSStock1QIncomeStatement,
    "y_income_statement": EODUSStock1YIncomeStatement,
    "q_cashflow_statement": EODUSStock1QCashflowStatement,
    "y_cashflow_statement": EODUSStock1YCashflowStatement,
}

class EODFundamentalRecorder(ListRecorder):
    base_url = EOD_BASE_URL
    api_token = EOD_API_KEY
    endpoint = "fundamentals/{symbol}"
    params = {"fmt": "json"}
    save_size = 1

    def __init__(self,
                #  entity_schema,
                 schema_map,
                 cleaner, 
                 query_params:dict=None, 
                 **kwargs): 
        super().__init__(
                        #  entity_schema=entity_schema,
                         schema_map=schema_map,
                         cleaner = cleaner,
                         query_params=query_params, 
                         **kwargs)


if __name__ == "__main__":
    from infra.transition.db_manager import DBManager  # 如果你写在单独模块
    from tiger_api.domains.eod.us.stock.base import Base 
    DBManager.register_schema("eod", "us", "stock", "fundamental", Base)
    from tiger_api.utils.download_tracker import DownloadProgressTracker  # 如果你写在单独模块

    # 第一次获取全市场 symbol
    all_symbols = EODUSStockBasics.get_symbols(exchanges="US")

    # 初始化 tracker（缓存保存在 progress/us_eod/）
    tracker = DownloadProgressTracker(
        name="us_eod",
        symbols=all_symbols,
        max_idle_days=10,
    )

    # 获取待下载的 symbol 列表（每次最多 1000 个）
    symbols = tracker.get_remaining(max_count=500000)

    if not symbols:
        print("✅ 所有 symbol 已处理完毕！")
    else:
        try:
            # 执行 recorder 下载任务
            recorder = EODFundamentalRecorder(
                cleaner=eod_fundamental_pipeline,
                schema_map=us_stock_data_schema_map,
                exchange="US"
            )
            recorder.run(symbols=symbols)

            # 下载成功后标记已完成
            tracker.mark_done(symbols)
            print(f"✅ 成功下载并保存 {len(symbols)} 个 symbol 进度。")
        except Exception as e:
            print(f"❌ 下载过程中出错：{e}")
            # ❌ 不调用 mark_done，保持未完成状态用于下次重试

