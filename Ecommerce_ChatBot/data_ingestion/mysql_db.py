import os
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from dotenv import load_dotenv

load_dotenv()

def create_sql_engine(user_name, password, server, db_name):
    if not all([user_name, password, server, db_name]):
        raise ValueError("user_name, password, server and db_name are required")

    url = URL.create(
        "mysql+mysqlconnector", 
        username=user_name,
        password=password, 
        host=server, 
        database=db_name
    )
    
    return create_engine(url)

engine = create_sql_engine("root", os.getenv("DB_PASSWORD"), "localhost", "ecommerce")

def run_query(query, params=None, index=None) -> pd.DataFrame:
    if query.strip().upper().startswith('SELECT'):
        try:
            df = pd.read_sql(text(query), con=engine, params=params, index_col=index).to_dict(orient='records')
            return df
        except Exception as e:
            raise ValueError(f"Error in executing SQL: {e}") from e