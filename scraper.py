import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

# Website URL
url = "https://books.toscrape.com/"

try:
    # Send request to website
    response = requests.get(url)
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Store scraped data
    books = []

    # Find all book items
    for book in soup.find_all("article", class_="product_pod"):
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find("p", class_="instock availability").text.strip()

        books.append({
            "Title": title,
            "Price": price,
            "Availability": availability
        })

    # Create data folder if it doesn't exist
    os.makedirs("data", exist_ok=True)

    # Save to CSV
    df = pd.DataFrame(books)
    file_path = "data/dataset.csv"
    df.to_csv(file_path, index=False)

    print("✅ Scraping completed successfully!")
    print(f"✅ Dataset saved to: {file_path}")
    print("\nFirst 5 Records:")
    print(df.head())

except requests.exceptions.RequestException as e:
    print("❌ Error while accessing website:")
    print(e)

except Exception as e:
    print("❌ Unexpected error:")
    print(e)