
from fastapi import FastAPI, Depends
from models import product
from config import session, engine
import database_models
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware


database_models.Base.metadata.create_all(bind=engine)

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

def get_db():

    db=session()
    try:
        yield db
    finally:
        db.close()

products=[
    product(id=1,name="Mobile",description="flagship mobile",price=200,quantity=20),
    product(id=2,name="PC",description="gaming PC",price=990,quantity=10),
    product(id=3,name="Headphone",description="budget headPhone",price=20,quantity=15),
]

def initDb():
    db= session()
    count= db.query(database_models.product).count
    if count==0:
        for product in products:
            db.add(database_models.product(**product.model_dump()))
        db.commit()

initDb()


@app.get("/")
def greet():
    # print("Welcome to fastApi learning!!")
    return "Welcome to fastApi learning!!"

# get all product
@app.get("/products")
def get_all_products(db: Session=Depends(get_db)):
    db_products= db.query(database_models.product).all()
    return db_products

# get a individual product 
@app.get("/products/{id}")
def get_product_by_id(id:int, db: Session=Depends(get_db)):
    selected_product= db.query(database_models.product).filter(database_models.product.id==id).first()
    if selected_product:
        return selected_product
    return "Product Not Found!!"


# add a product
@app.post("/products")
def add_product(product : product, db:Session=Depends(get_db)):
    db.add(database_models.product(**product.model_dump()))
    db.commit()
    return "product added successfully"


# update product
@app.put("/products/{id}")
def update_product(id:int ,product: product, db:Session=Depends(get_db)):
        get_product= db.query(database_models.product).filter(database_models.product.id==id).first()
        if get_product:
            get_product.name= product.name
            get_product.description= product.description
            get_product.price= product.price
            get_product.quantity= product.quantity
            db.commit()
            return "Product updated successfully"
        return "product not found!!"

# delete product 
@app.delete("/products/{id}")
def delete_product(id:int, db:Session=Depends(get_db)):
    get_product=db.query(database_models.product).filter(database_models.product.id==id).first()
    if get_product:
        db.delete(get_product)
        db.commit()
        return "product deleted"
    return "product not found!!"