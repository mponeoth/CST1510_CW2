from app_model.db import connect_db
from app_model.records import load_csv, get_data_as_dataframe

if __name__ == "__main__":

    conn = connect_db()

    try:
        confirm = input("Replace earthquake data? (yes/no): ")

        if confirm.lower().strip() == "yes":

            ok, message = load_csv(conn)
            print(message)

            if ok:
                df = get_data_as_dataframe(conn)
                print(df.head())
                print("Total records:", len(df))

        else:
            print("Data loading cancelled.")

    finally:
        conn.close()