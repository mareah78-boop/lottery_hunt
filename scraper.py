import os
import re
from datetime import datetime
import pandas as pd
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

DATA_DIR = "data"
CSV_PATH = os.path.join(DATA_DIR, "fl_scratch_data.csv")
TARGET_URL = "https://floridalottery.com/games/scratch-offs/top-remaining-prizes"

def clean_currency(val):
    if pd.isna(val):
        return 0
    clean = re.sub(r"[^\d]", "", str(val))
    return int(clean) if clean else 0

def scrape():
    os.makedirs(DATA_DIR, exist_ok=True)
    print(f"Loading {TARGET_URL} in headless browser...")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
        )
        page.goto(TARGET_URL, wait_until="networkidle", timeout=45000)
        page.wait_for_selector("tr:has-text('(#')", state="attached", timeout=20000)
        html_content = page.content()
        browser.close()

    soup = BeautifulSoup(html_content, "html.parser")
    tables = soup.find_all("table")

    rows = []
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for table in tables:
        for tr in table.find_all("tr")[1:]:
            cols = [td.get_text(strip=True) for td in tr.find_all("td")]
            if len(cols) >= 4:
                # Format: "CA$H IN HAND(#5063)"
                raw_game = cols[0]
                num_match = re.search(r"\(#(\d+)\)", raw_game)
                game_num = int(num_match.group(1)) if num_match else 0
                game_name = re.sub(r"\(#\d+\)", "", raw_game).strip().upper()

                top_prize = clean_currency(cols[1])

                # Format: "3 of 4" or "6 of 20*"
                rem_match = re.search(r"([\d,]+)\s+of\s+([\d,]+)", cols[2], re.IGNORECASE)
                if rem_match:
                    top_left = clean_currency(rem_match.group(1))
                    top_total = clean_currency(rem_match.group(2))
                else:
                    top_left, top_total = 0, 0

                price = clean_currency(cols[3])

                odds_by_price = {1: 4.65, 2: 4.40, 3: 4.00, 5: 3.95, 10: 3.40, 20: 2.95, 30: 2.85, 50: 4.10}
                odds = odds_by_price.get(price, 4.0)

                pool_est = int(top_total * (odds * 50000)) if top_total > 0 else 10000000
                depletion = round((1 - (top_left / top_total)) * 100, 1) if top_total > 0 else 100.0
                high_edge = (depletion > 75.0) and (top_left > 0)

                rows.append([
                    game_name, game_num, price, top_prize,
                    top_left, top_total, odds, pool_est,
                    depletion, high_edge, now_str
                ])

    if not rows:
        raise ValueError("Rendered page but no scratch-off prize rows found.")

    headers = [
        "Game Name", "Game No.", "Ticket Price ($)", "Top Prize ($)",
        "Top Prizes Left", "Total Top Prizes", "Overall Odds (1 in X)",
        "Original Pool", "Depletion Sold (%)", "High Edge", "Last Synced"
    ]

    df = pd.DataFrame(rows, columns=headers)
    df.to_csv(CSV_PATH, index=False)
    print(f"Saved {len(df)} games to {CSV_PATH} at {now_str}")
    return df

if __name__ == "__main__":
    scrape()