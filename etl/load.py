import pandas as pd
from sqlalchemy import create_engine

from etl.config import DB_CONFIG


user = DB_CONFIG["DB_USER"]
dbname = DB_CONFIG["DB_NAME"]
passwd = DB_CONFIG["DB_PASSWORD"]
port = DB_CONFIG["DB_PORT"]
host = DB_CONFIG["DB_HOST"]


engine = create_engine(f"postgresql+psycopg2://{user}:{passwd}@{host}:{port}/{dbname}?sslmode=require")

def load_news(data):
    if not data:
        print("No data to load")
        return
    _df = pd.DataFrame(data)
    _df.to_sql(name="news", con=engine, if_exists="replace", index=False)

    print(f"Loaded {len(_df)} records")

