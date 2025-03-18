import requests
from bs4 import BeautifulSoup
from .models import Auction

def scrape_godaddy_auctions():
    url = "https://auctions.godaddy.com/beta"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")

        # Find auction table (you may need to inspect the webpage for the correct selector)
        auction_rows = soup.find_all("tr", class_="auction-row-class")  # Adjust class based on page structure

        for row in auction_rows:
            columns = row.find_all("td")

            domain = columns[0].text.strip()  # Adjust index if structure is different
            bids = int(columns[1].text.strip()) if columns[1].text.strip().isdigit() else 0
            price = float(columns[2].text.strip().replace("$", ""))
            traffic = int(columns[3].text.strip()) if columns[3].text.strip().isdigit() else 0
            age = int(columns[4].text.strip()) if columns[4].text.strip().isdigit() else 0
            estimated_value = float(columns[5].text.strip().replace("$", ""))

            # Store in database
            Auction.objects.update_or_create(
                domain=domain,
                defaults={"bids": bids, "price": price, "traffic": traffic, "age": age, "estimated_value": estimated_value}
            )

    else:
        print("Failed to retrieve data from GoDaddy Auctions")
