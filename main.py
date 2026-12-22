
from src.scraper import PlaywrightScraper
from src.extractor import PriceExtractor
from src.excel_manager import ExcelManager
from src.config_loader import load_urls
from src.tracker import PriceTracker
from pathlib import Path
import logging

BASE_DIR = Path(__file__).resolve().parent

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "tracker.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def main():
    logging.info("Daily price tracker started")
    urls = load_urls()

    scraper = PlaywrightScraper()
    extractor = PriceExtractor()
    BASE_DIR = Path(__file__).resolve().parent

    excel_manager = ExcelManager(
    BASE_DIR / "data" / "price_history.xlsx"
    )
    tracker = PriceTracker(
        scraper,
        extractor,
        excel_manager,
        urls
    )

    try:
        tracker.run()
        logging.info("Daily price tracker completed")

    except Exception:
        logging.exception("Price tracking failed")
    
    finally:
        try:
            scraper.close()
            logging.info("Browser closed successfully")
        except Exception:
            logging.exception("Failed to close browser")


if __name__ == "__main__":
    main()
