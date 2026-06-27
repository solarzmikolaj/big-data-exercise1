import sqlite3
import pandas as pd
from typing import Dict

def save_to_sqlite(df: pd.DataFrame, db_path: str):
    """
    Saves the countries DataFrame to the 'kraje' table inside an SQLite database.
    """
    conn = sqlite3.connect(db_path)
    try:
        # Save DataFrame replacing existing table, without index
        df.to_sql(name="kraje", con=conn, if_exists="replace", index=False)
    finally:
        conn.close()

def run_analysis_queries(db_path: str) -> Dict[str, pd.DataFrame]:
    """
    Executes SQL queries to answer the assignment questions and returns the results.
    """
    conn = sqlite3.connect(db_path)
    queries = {
        "world_population": """
            SELECT 
                SUM(populacja) AS laczna_populacja_swiata 
            FROM kraje
        """,
        "top_10_populous": """
            SELECT 
                nazwa, 
                populacja 
            FROM kraje 
            WHERE populacja IS NOT NULL
            ORDER BY populacja DESC 
            LIMIT 10
        """,
        "region_stats": """
            SELECT 
                region, 
                COUNT(nazwa) AS liczba_krajow, 
                ROUND(AVG(populacja), 2) AS srednia_populacja 
            FROM kraje 
            WHERE region IS NOT NULL
            GROUP BY region
            ORDER BY liczba_krajow DESC
        """,
        "larger_than_poland": """
            SELECT 
                nazwa, 
                powierzchnia 
            FROM kraje 
            WHERE powierzchnia > 312679 
            ORDER BY powierzchnia DESC
        """,
        "highest_density": """
            SELECT 
                nazwa, 
                populacja, 
                powierzchnia, 
                (populacja / powierzchnia) AS gestosc_zaludnienia 
            FROM kraje 
            WHERE powierzchnia > 0 AND populacja IS NOT NULL AND powierzchnia IS NOT NULL
            ORDER BY gestosc_zaludnienia DESC 
            LIMIT 1
        """
    }
    
    results = {}
    try:
        for key, sql in queries.items():
            results[key] = pd.read_sql_query(sql, conn)
    finally:
        conn.close()
        
    return results
