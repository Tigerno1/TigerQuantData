import requests
from domains.edgar.us_stock_codes import EDGARUSStockCodes
from utils.time_converter import TimeConverter
from logger import get_logger
log = get_logger(__name__)

class EDGARUSStockCodesRecorder:
    """
    A recorder class to fetch and save US stock tickers from SEC.
    """
    def __init__(self):
        """
        Initialize the recorder with the SEC URL and headers.

        :param url: SEC endpoint URL.
        :param headers: HTTP headers for the SEC request.
        """
        self.url = "https://www.sec.gov/files/company_tickers.json"
        self.headers = {
        "User-Agent": "Your Name Contact: your_email@example.com"
    }

    def fetch_data(self):
        """
        Fetch tickers from the SEC API.

        :return: Parsed JSON response containing tickers.
        :raises: Exception if the request fails.
        """
        try:
            response = requests.get(self.url, headers=self.headers)
            response.raise_for_status()  # Raise HTTPError for bad responses
            tickers = response.json()
            return tickers
        except requests.exceptions.RequestException as e:
            log.error(f"Failed to fetch SEC data: {e}")

    def save_data(self, tickers):
        """
        Save the fetched tickers to the database using EDGARUSStockTickers.

        :param tickers: Parsed JSON response containing tickers.
        """
        try:
            tickers_list = [{**value, "id": value["ticker"], "code": value["ticker"], "date_updated": TimeConverter.utc_now()} for value in tickers.values()]
            EDGARUSStockCodes.save_data(tickers_list)
            log.info(f"Successfully saved {len(tickers_list)} tickers.")
        except Exception as e:
            log.error(f"Failed to save tickers: {e}")

    def record_data(self):
        """
        Fetch and save tickers in a single operation.
        """
        log.info("Fetching US stock tickers...")
        tickers = self.fetch_data()
        log.info("Saving tickers to the database...")
        self.save_data(tickers)
        log.info("Operation completed successfully.")


if __name__ == "__main__":
    # Create and run the recorder
    recorder = EDGARUSStockCodesRecorder()
    recorder.record_data()

