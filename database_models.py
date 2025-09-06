from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column,Integer, String, Float

Base= declarative_base()


class product(Base):

    __tablename__= "products_info"

    id= Column(Integer, primary_key=True, index=True)
    name=Column(String(50))
    description= Column(String(200))
    price=Column(Float)
    quantity=Column(Integer)