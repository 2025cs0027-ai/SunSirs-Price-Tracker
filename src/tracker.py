
from datetime import date
import logging

class PriceTracker:

    def __init__(self, scraper, extractor, excel_manager, urls):
        self.scraper = scraper
        self.extractor = extractor
        self.excel_manager = excel_manager
        self.urls = urls

    def run(self):
        target_date = date.today()
        records = []

        for material, url in self.urls.items():
            logging.info("Fetching price for %s", material)

            try:
                html = self.scraper.fetch_page(url)

                record = self.extractor.extract_daily_price(
                    html,
                    material,
                    target_date
                )

                records.append(record)
                logging.info(
                "Processed %s: date=%s, price=%s",
                material,
                record.date,
                record.price
                 )
            except Exception:
                  logging.exception("Failed to process %s", material)

        if records:
            self.excel_manager.save_records(records, self.urls)
