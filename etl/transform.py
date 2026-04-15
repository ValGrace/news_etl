from datetime import datetime
# from extract import extract_news

# articles = extract_news()
def transform_news(articles):
    cleaned_data = []

    for article in articles:
        cleaned_data.append({
            "source": article.get("source", {}).get("name"),
            "author": article.get("author"),
            "title": article.get("title"),
            "published_at": article.get("publishedAt"),
            "inserted_at": datetime.now()
        })
    return cleaned_data

# transform_news(articles)