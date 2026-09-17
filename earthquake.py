from sqlalchemy import create_engine

username = "postgres"
password = "jaan02"
host = "localhost"
port = "5432"
database = "earthquake_db"

DATABASE_URL = (
f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
)

engine = create_engine(DATABASE_URL)




