# tiger_api/sdk/client.py

from typing import Optional, Any, List, Dict
from tiger_api.bootstrap.init_runtime import init_runtime
from tiger_api.infra.registry.table_registry import TableRegistry
from tiger_api.infra.transition.db_manager import DBManager

def fetch(
    provider: str,
    region: str,
    sec_type: str,
    freq: str,
    name: str,
    variant: Optional[str] = None,
) -> Optional[Dict[str, Any]]:
    """
    Fetch one row (best for static datasets or latest snapshot tables).
    """
    init_runtime()

    table = TableRegistry.find_table(
        provider=provider,
        region=region,
        sec_type=sec_type,
        name=name,
        freq=freq,
        variant=variant
    )

    Model = DBManager.get_model_by_table(table)
    return Model

if __name__ == "__main__":
    
    cls = fetch("eod", "us", "stock", "1d", "price")
    data = cls.get_data(code="AAPL", start="2020-04-01", end="2020-05-10")
    print(data)  

    # from tiger_api.infra.registry.table_registry import TableRegistry

    # want = ("eod","us","stock","price","1d",None)
    # print("WANT =", want)

    # for t, m in TableRegistry.all():
    #     if t == "eod_us_stock_1d_price":
    #         print("FOUND TABLE:", t)
    #         print("META:",
    #             m.provider, m.region, m.sec_type, m.name,
    #             TableRegistry._norm_freq(m.freq),
    #             TableRegistry._norm_variant(m.variant))

