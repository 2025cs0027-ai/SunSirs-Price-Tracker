
from bs4 import BeautifulSoup
from datetime import datetime

from src.models import PriceRecord


class PriceExtractor:

    def extract_prices(self, html, material, year):

        soup = BeautifulSoup(html, "html.parser")

        price_list = soup.find("ul", class_="zwd_table")

        records = []

        if price_list:

            rows = price_list.find_all(
                "li", class_="zwd_table_li"
            )

            for row in rows:

                values = row.find_all("p")

                data = [
                    value.get_text(strip=True)
                    for value in values
                ]

                if len(data) != 3:
                    continue

                if data[0] == "Commodity":
                    continue

                raw_material = data[0]
                price = float(data[1])

                price_date = datetime.strptime(
                    data[2] + "/" + str(year),
                    "%m/%d/%Y"
                ).date()

                record = PriceRecord(
                    date=price_date,
                    raw_material=raw_material,
                    price=price,
                    unit="RMB/ton"
                )

                records.append(record)

        return records


    def extract_daily_price(self, html, material, target_date):

        soup = BeautifulSoup(html, "html.parser")

        price_list = soup.find("ul", class_="zwd_table")

        if price_list:

            rows = price_list.find_all(
                "li", class_="zwd_table_li"
            )

            for row in rows:

                values = row.find_all("p")

                data = [
                    value.get_text(strip=True)
                    for value in values
                ]

                if len(data) != 3:
                    continue

                if data[0] == "Commodity":
                    continue

                if data[0] != material:
                    continue

                price_date = datetime.strptime(
                    data[2] + "/" + str(target_date.year),
                    "%m/%d/%Y"
                ).date()

                if price_date == target_date:

                    return PriceRecord(
                        date=target_date,
                        raw_material=material,
                        price=float(data[1]),
                        unit="RMB/ton"
                    )

        # Today's reported price was not found
        return PriceRecord(
            date=target_date,
            raw_material=material,
            price=None,
            unit="RMB/ton"
        )
