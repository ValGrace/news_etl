from etl.extract import extract_news
from etl.transform import transform_news
from etl.load import load_news

def run_pipeline():
    try:
        articles = extract_news()

        if not articles:
            print("No articles found")
            return
        
        transformed_data = transform_news(articles)

        if not transformed_data:
            print("No data transformed")
            return
        load_news(transformed_data)
    
    except Exception as e:
        print(f"Pipeline failed : {e}")
