import time
import random
import pandas as pd
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium_stealth import stealth
from bs4 import BeautifulSoup


def get_url(item):
    template = 'https://www.amazon.in/s?k={}'
    item = item.replace(' ', '+')
    return template.format(item)


def get_record(card):
    # Product name/title
    title_tag = card.find('h2', class_='a-size-mini') 
    if not title_tag:
        title_tag = card.find('h2')
    if not title_tag:
        title_tag = card.find('span', class_='a-size-medium')
    if not title_tag:
        title_tag = card.find('a', class_='s-link-style')

    product_name = title_tag.get_text(strip=True) if title_tag else 'NOT AVAILABLE'

    # Price
    price_tag = card.find('span', class_='a-price-whole')
    if not price_tag:
        price_tag = card.find('span', class_='a-offscreen')
    if not price_tag:
        price_container = card.find('span', class_='a-price')
        if price_container:
            price_tag = price_container.find('span', class_='a-offscreen')

    price = price_tag.get_text(strip=True) if price_tag else 'NOT AVAILABLE'

    # Rating
    rating_tag = card.find('span', class_='a-icon-alt')
    if not rating_tag:
        rating_icon = card.find('i', class_='a-icon-star-small')
        if rating_icon:
            rating_tag = rating_icon.find_next('span', class_='a-icon-alt')
    if not rating_tag:
        rating_span = card.find('span', string=lambda text: text and 'out of 5 stars' in text)
        rating_tag = rating_span

    rating = rating_tag.get_text(strip=True) if rating_tag else 'NOT AVAILABLE'
    # Clean rating text (extract just the number)
    if rating != 'NOT AVAILABLE' and 'out of 5 stars' in rating:
        rating = rating.split(' out of 5 stars')[0]

    # Reviews count
    reviews_tag = card.find('span', class_='a-size-base')
    if not reviews_tag:
        # Look for review count in parentheses
        all_spans = card.find_all('span')
        for span in all_spans:
            text = span.get_text(strip=True)
            if '(' in text and ')' in text and any(char.isdigit() for char in text):
                reviews_tag = span
                break
    if not reviews_tag:
        # Alternative: look for links with review counts
        review_links = card.find_all('a')
        for link in review_links:
            text = link.get_text(strip=True)
            if '(' in text and ')' in text and any(char.isdigit() for char in text):
                reviews_tag = link
                break

    reviews = reviews_tag.get_text(strip=True) if reviews_tag else 'NOT AVAILABLE'
    # Clean reviews text (extract number from parentheses if present)
    if reviews != 'NOT AVAILABLE' and '(' in reviews and ')' in reviews:
        try:
            reviews = reviews.split('(')[1].split(')')[0]
        except:
            pass

    # Product availability
    availability_tag = card.find('span', class_='a-color-success')
    if not availability_tag:
        availability_tag = card.find('span', class_='a-color-base')
    if not availability_tag:
        # Look for delivery info
        delivery_spans = card.find_all('span')
        for span in delivery_spans:
            text = span.get_text(strip=True).lower()
            if any(keyword in text for keyword in ['delivery', 'stock', 'available', 'ships', 'get it by']):
                availability_tag = span
                break
    if not availability_tag:
        # Check for "Currently unavailable" or similar
        unavailable_spans = card.find_all('span')
        for span in unavailable_spans:
            text = span.get_text(strip=True).lower()
            if any(keyword in text for keyword in ['unavailable', 'out of stock', 'temporarily']):
                availability_tag = span
                break

    availability = availability_tag.get_text(strip=True) if availability_tag else 'NOT AVAILABLE'

    return {
        "ProductName": product_name,
        "Price": price,
        "Rating": rating,
        "Reviews": reviews,
        "ProductAvailability": availability
    }


def main(search_term):
    records = []
    url = get_url(search_term)

    # Selenium setup
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")
    options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    options.add_argument("--headless")

    driver = webdriver.Chrome(options=options)

    stealth(driver,
            languages=["en-US", "en"],
            vendor="Google Inc.",
            platform="Win32",
            webgl_vendor="Intel Inc.",
            renderer="Intel Iris OpenGL Engine",
            fix_hairline=True,
    )

    driver.get(url)
    time.sleep(5)

    # Scroll to load more content
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
    time.sleep(2)

    page_num = 1
    while True:
        soup = BeautifulSoup(driver.page_source, 'html.parser')

        # Find product cards using multiple selectors
        cards = soup.select("div[data-component-type='s-search-result']")
        if not cards:
            cards = soup.select("div.s-result-item")
        if not cards:
            cards = soup.select("div[data-index]")

        print(f"📄 Page {page_num}: Found {len(cards)} product cards")

        for card in cards:
            try:
                record = get_record(card)
                # Only add records where we found at least product name
                if record["ProductName"] != 'NOT AVAILABLE':
                    records.append(record)
                    print(f"✅ Added: {record['ProductName'][:50]}...")
            except Exception as e:
                print(f"⚠️ Error parsing card: {e}")

        # Look for next page button
        next_btn = soup.find('a', {'class': 's-pagination-next'})
        if not next_btn:
            next_btn = soup.find('a', text='Next')
        if not next_btn:
            # Alternative next button selector
            next_btn = soup.find('a', {'aria-label': 'Go to next page'})

        if next_btn and next_btn.get('href') and 'disabled' not in str(next_btn):
            next_url = 'https://www.amazon.in' + next_btn['href']
            print(f"🔄 Moving to page {page_num + 1}")
            driver.get(next_url)
            page_num += 1
            time.sleep(random.uniform(3, 6))
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
        else:
            print("🏁 No more pages found")
            break

        # if page_num > 2:
        #     print("⏹️ Reached maximum page limit (5 pages)")
        #     break

    driver.quit()

    # Create DataFrame and save to CSV
    df = pd.DataFrame(records)
    filename="{}_details.csv".format(search_term)
    df.to_csv(filename, index=False, encoding="utf-8")

    print(f"\n🎉 Successfully scraped {len(df)} products across {page_num} pages")
    print("📊 Data saved to: {}".format(filename))

    return df


if __name__ == "__main__":
    search_term = input("🔍 Enter product to search for: ")
    main(search_term)
