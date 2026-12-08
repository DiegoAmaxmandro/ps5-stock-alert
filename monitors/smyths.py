
import requests
from bs4 import BeautifulSoup

SMYTHS_URL = (
    "https://www.smythstoys.com/ie/en-ie/"
    "gaming-and-tech/playstation-5/"
    "playstation-5-consoles/c/SM06046101"
)


def inspect_smyths_page():

    print("Connecting to Smyths Toys Ireland...")

    headers = {
        "User-Agent": "PS5StockAlert/1.0"
    }

    try:
        response = requests.get(
            SMYTHS_URL,
            headers=headers,
            timeout=30
        )

        print(f"HTTP status: {response.status_code}")
        print(f"Page URL: {response.url}")

        if response.status_code == 403:
            print("Access denied by Smyths.")
            return

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        if soup.title:
            print(f"Page title: {soup.title.get_text(strip=True)}")

        page_text = soup.get_text(" ", strip=True)

        print("\n--- Availability indicators ---")

        phrases = [
            "In stock",
            "Out of stock",
            "Add to basket",
            "Available for delivery",
            "Check store availability"
        ]

        for phrase in phrases:
            count = page_text.lower().count(phrase.lower())
            print(f"{phrase}: {count} occurrence(s)")

        print("\n--- PS5 product references ---")

        links_found = 0

        for link in soup.find_all("a", href=True):

            name = link.get_text(" ", strip=True)

            if "playstation 5" in name.lower() or "ps5" in name.lower():
                print(f"Product: {name}")
                print(f"URL: {link['href']}")
                links_found += 1

        print(f"\nProduct links found: {links_found}")

        print("\nInspection completed.")

    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")


if __name__ == "__main__":
    inspect_smyths_page()
