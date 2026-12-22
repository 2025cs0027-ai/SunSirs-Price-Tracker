
from pathlib import Path
from openpyxl import Workbook, load_workbook
import logging
from datetime import datetime


class ExcelManager:

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def save_records(self, records, source_urls):

        # Create the data folder if it doesn't exist
        self.file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Open an existing workbook or create a new one
        if self.file_path.exists():
            workbook = load_workbook(self.file_path)
            sheet = workbook.active

        else:
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Price History"

            sheet.append([
                "Date",
                "Raw material",
                "Price",
                "Unit",
                "Source URL"
            ])

        # Collect existing date-material combinations
        existing_records = set()

        for row in sheet.iter_rows(min_row=2, values_only=True):

            existing_date = row[0]

            if isinstance(existing_date, datetime):
                existing_date = existing_date.date()

            if existing_date and row[1]:
                existing_records.add((existing_date, row[1]))

        # Add new records
        for record in records:

            key = (record.date, record.raw_material)

            if key in existing_records:
                logging.warning(
                    "Skipping duplicate: %s for %s",
                    record.raw_material,
                    record.date
                )
                continue

            price = (
                record.price
                if record.price is not None
                else "Not Available"
            )

            source_url = source_urls.get(
                record.raw_material,
                ""
            )

            sheet.append([
                record.date,
                record.raw_material,
                price,
                record.unit,
                source_url
            ])

            existing_records.add(key)

        # Make all existing URLs clickable
        for row in range(2, sheet.max_row + 1):

            url_cell = sheet.cell(row=row, column=5)

            if url_cell.value:
                url_cell.hyperlink = str(url_cell.value)
                url_cell.style = "Hyperlink"

        # Save workbook
        workbook.save(self.file_path)

        logging.info(
            "Excel file saved successfully: %s",
            self.file_path
        )
