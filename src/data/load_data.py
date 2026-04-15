# src/data/load_data.py

import sqlalchemy
import pandas as pd
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

def get_connection():
    """Create MySQL connection"""
    try:
        engine = sqlalchemy.create_engine(
            f"mysql+pymysql://{os.getenv('DB_USER')}:"
            f"{os.getenv('DB_PASSWORD')}@"
            f"{os.getenv('DB_HOST')}:"
            f"{os.getenv('DB_PORT')}/"
            f"{os.getenv('DB_NAME')}"
        )
        print("✅ Connected to MySQL successfully")
        return engine
    
    except Exception as e:
        print(f" Connection failed: {e}")
        return None
    

def load_csv_to_mysql(csv_path, table_name):
    """Load any CSV file into MySQL table"""
    engine = get_connection()
    
    if engine is None:
        return
    
    try:
        # Read CSV
        df = pd.read_csv(csv_path)
        
        # Load to MySQL
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists='replace',
            index=False
        )
        print(f"✅ {table_name} loaded — {len(df)} rows inserted")
    
    except Exception as e:
        print(f" Failed to load {table_name}: {e}")


def fetch_from_mysql(query):
    """Fetch data from MySQL using SQL query"""
    engine = get_connection()
    
    if engine is None:
        return None
    
    try:
        df = pd.read_sql(query, engine)
        print(f"✅ Query successful — {len(df)} rows returned")
        return df
    
    except Exception as e:
        print(f" Query failed: {e}")
        return None