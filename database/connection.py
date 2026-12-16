# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker,declarative_base

# DATABASE_URL =  "postgresql://postgres:lyfNg0_BG!2k25@localhost:5432/lyfngo_dev"

# engine = create_engine(DATABASE_URL)

# SessionLocal = sessionmaker(
#     autocommit = False,
#     autoflush=False,
#     bind=engine
# )


# Base = declarative_base()

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()    
import psycopg2
from psycopg2.extras import RealDictCursor

def get_dbconnection():
    conn = psycopg2.connect(
        host = '192.168.30.14',
        database="lyfngo_sit",
        user="lyfngobg1",
        password="lyfNg0_BG!2k25",
        port="5432"
    )

    return conn
