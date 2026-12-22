
from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class PriceRecord:
    date: date
    raw_material: str
    price: Optional[float]
    unit: str
