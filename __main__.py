from tiger_api.sdk.client import fetch

def main():
    cls = fetch("eod", "us", "stock", "1q", "balance_sheet")
    data = cls.get_data(
        code="AAPL",
        start="2020-04-01 05:00:00"
    )
    print(data)

if __name__ == "__main__":
    main()