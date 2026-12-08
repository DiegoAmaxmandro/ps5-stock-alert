
import requests
from bs4 import BeautifulSoup

CURRYS_URL = "https://www.currys.ie/products/sony-playstation-5-10292177.html"


def inspect_currys_page():
    """Fetch and inspect the Currys PS5 catalogue."""

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/131.0.0.0 Safari/537.36"
        )
    }

    print("Connecting to Currys Ireland...")

    response = requests.get(
        CURRYS_URL,
        headers=headers,
        timeout=30
    )

    print(f"HTTP status: {response.status_code}")
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    print(f"Page title: {soup.title.get_text(strip=True)}")

    page_text = soup.get_text(" ", strip=True)

    phrases = [
        "Out of stock",
        "Sorry, this item is currently out of stock",
        "Add to basket",
        "Fast nationwide delivery",
        "Collect from"
    ]

    print("\n--- Availability indicators ---")

    for phrase in phrases:
        count = page_text.lower().count(phrase.lower())
        print(f"{phrase}: {count} occurrence(s)")

    print("\n--- PS5 product references ---")

    links_found = 0

    for link in soup.find_all("a", href=True):
        name = link.get_text(" ", strip=True)

        if "playstation 5" in name.lower():
            print(f"Product: {name}")
            print(f"URL: https://www.currys.ie{link['href']}")
            links_found += 1

    print(f"\nProduct links found: {links_found}")

    print("\nInspection completed.")


if __name__ == "__main__":
    inspect_currys_page()
