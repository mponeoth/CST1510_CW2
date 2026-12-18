
from pathlib import Path
import sqlite3
import pandas as pd

PATH = Path(__file__).parent.parent / "DATA" / "raw.csv"

def load_csv(conn, csv_path=PATH):
    """"Load a CSV file into database. """
    df = pd.read_csv(csv_path)
    df.to_sql('COVVID29',conn, if_exists='replace', index=False)
    return True, "CSV data loaded into database."


def get_data_as_dataframe(conn):
    """"Retrieve all data from the COVVID29 table as a pandas DataFrame. """
    query = "SELECT * FROM COVVID29"
    df = pd.read_sql_query(query,conn)
    return df

