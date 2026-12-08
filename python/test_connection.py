import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

load_dotenv()

url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database="nk_source",
)
engine = create_engine(url)

with engine.connect() as conn:
    message = conn.execute(text("SELECT 'Connection works!'")).scalar()
    print(message)

    databases = conn.execute(text("SHOW DATABASES")).fetchall()
    print("Databases I can see:", [d[0] for d in databases])