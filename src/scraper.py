
from abc import ABC, abstractmethod
import requests


class BaseScraper(ABC):

    @abstractmethod
    def fetch_page(self, url: str) -> str:
        pass




class RequestsScraper(BaseScraper):

   
    def fetch_page(self, url):

        for attempt in range(1, 4):

            try:
                print(f"Fetching page (attempt {attempt}/3)...")

                self.page.goto(
                    url,
                    wait_until="commit",
                    timeout=90000
                )

                self.page.wait_for_timeout(5000)

                html = self.page.content()

                print("Page title:", self.page.title())

                return html

            except Exception as error:
                print("Attempt failed:", error)

                if attempt == 3:
                    raise




from playwright.sync_api import sync_playwright




class PlaywrightScraper(BaseScraper):

    def __init__(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=True
        )
        self.page = self.browser.new_page()

    def fetch_page(self, url):

        self.page.goto(
            url,
            wait_until="commit",
            timeout=60000
        )

        self.page.wait_for_timeout(5000)

        html = self.page.content()

        print("Page title:", self.page.title())

        return html

    def close(self):
        self.browser.close()
        self.playwright.stop()
