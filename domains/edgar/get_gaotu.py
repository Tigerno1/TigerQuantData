import os 
from edgar import *
from conf import DATA_PATH


# 确保目录存在（可选）
os.makedirs(DATA_PATH, exist_ok=True)

# 拼接完整路径
save_dir = os.path.join(DATA_PATH, "tmp")
os.makedirs(save_dir, exist_ok=True)

set_identity("zhangyuanhu1hao@163.com")
company=Company("GOTU")

filing = company.latest("20-F")

# Parse XBRL data
xbrl = XBRL.from_filing(filing)

# Access statements through the user-friendly API
statements = xbrl.statements

# Display financial statements
balance_sheet = statements.balance_sheet().to_dataframe()
income_statement = statements.income_statement().to_dataframe()
cash_flow = statements.cashflow_statement().to_dataframe()


# 保存 CSV
balance_sheet.to_csv(os.path.join(save_dir, "balance_sheet.csv"), index=False)
income_statement.to_csv(os.path.join(save_dir, "income_statement.csv"), index=False)
cash_flow.to_csv(os.path.join(save_dir, "cash_flow.csv"), index=False)


print(f"✅ balance_sheet 已保存至: {save_dir}")