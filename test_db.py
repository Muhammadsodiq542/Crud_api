from sqlalchemy import create_engine, text

DATABASE_URL = "postgresql+psycopg://postgres:12345678@localhost:5432/shop_db"

engine = create_engine(DATABASE_URL)

with engine.connect() as conn:
    result = conn.execute(text(("SELECT version()")))
    print(result.scalar())