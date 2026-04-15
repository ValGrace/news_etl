import requests
from etl.config import NEWS_API_KEY

def extract_news():
    url = f"https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey={NEWS_API_KEY}"

    try:
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        articles = data.get("articles", [])

        return articles
    except requests.exceptions.RequestException as e:
        print(f"Error fetching news: {e}")
