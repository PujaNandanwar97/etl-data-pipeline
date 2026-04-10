from sqlalchemy import create_engine

try:
    engine = create_engine("postgresql://postgres:1234@localhost:5432/etl_db")
    conn = engine.connect()
    print("Database Connected Successfully")
    conn.close()
except Exception as e:
    print("Error:", e)    