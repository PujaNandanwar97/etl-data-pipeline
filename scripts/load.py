from sqlalchemy import create_engine

def load_data(df):

    engine = create_engine("postgresql://postgres:1234@localhost:5432/etl_db")

    df.to_sql(
        "sales_data",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data Loaded to PostgreSQL")