from playwright.sync_api import sync_playwright, Page, Locator
import os
from datetime import date
import pandas as pd

os.makedirs('checks', exist_ok=True)


def get_checks_from_chase_site() -> None:

    def click_more_activity_until_all_checks_visible(page: Page, start_date: date) -> None:
        transactions: list[Locator] = page.locator("//div[contains(@id, 'ACTIVITY-dataTableId-subtable')]").all()
        transaction_date_text: str | None = transactions[-1].locator("/table/tbody/tr[1]/td[2]").text_content()
        while date.strptime(transaction_date_text, '%B %d, %Y').date() > start_date:
            page.locator("//*[@id='see-more-button_id']").click()
            transactions = page.locator("//div[contains(@id, 'ACTIVITY-dataTableId-subtable')]").all()
            transaction_date_text = transactions[-1].locator("/table/tbody/tr[1]/td[2]").text_content()


    with sync_playwright() as playwright:
        inputted_date: str = input('Enter the starting date in %b %d, %Y format: ')
        checks_file_path: str = input('Enter the checks file path: ')
        checks_df: pd.DataFrame = pd.read_csv(checks_file_path)

        starting_date: date = date.strptime(inputted_date, '%b %d, %Y')
        browser = playwright.chromium.connect_over_cdp('http://localhost:9222')
        contexts = browser.contexts[0]
        page = contexts.pages[0]

        page.locator("//mds-select").click()
        page.locator("//mds-select-option[@value='DEPOSITS']").click()

        total_rows: int = sum(1 for _ in checks_df.itertuples())
        for i, row in enumerate(checks_df.itertuples()):
            amount = row[3]
            date_value: date = date.strptime(row[1], '%m/%d/%Y')
            click_more_activity_until_all_checks_visible(page, starting_date)
            all_deposits: list[Locator] = page.locator("//a[normalize-space()='REMOTE ONLINE DEPOSIT # 1']").all()[:total_rows]
            all_deposits[total_rows - i - 1].click()

