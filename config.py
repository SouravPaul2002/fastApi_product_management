from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine


db_url="mysql+pymysql://root:@localhost:3306/FastApi_productDB"
engine= create_engine(db_url)
session= sessionmaker(autocommit=False, autoflush=False, bind=engine)