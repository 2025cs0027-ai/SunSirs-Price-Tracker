
import json
from pathlib import Path


def load_urls():
    file_path = Path(__file__).resolve().parent.parent / "config" / "urls.json"

    with open(file_path, "r", encoding="utf-8") as file:
        urls = json.load(file)

    return urls
