import requests
from bs4 import BeautifulSoup

# Your Medium profile URL
MEDIUM_URL = "https://medium.com/@bhargavit13"

def fetch_articles():
    """Fetch article titles and URLs from your Medium profile."""
    try:
        response = requests.get(MEDIUM_URL, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"Error fetching Medium page: {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    articles = []

    # Medium usually places article titles inside <h2> tags
    for h2 in soup.find_all("h2"):
        title = h2.get_text(strip=True)
        parent_link = h2.find_parent("a")

        if parent_link and parent_link.get("href"):
            url = parent_link["href"]
            articles.append({
                "title": title,
                "url": url
            })

    return articles

