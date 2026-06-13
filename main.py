from fastapi import FastAPI,Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session,engine
import database_models
from sqlalchemy.orm import Session
# Creating a backend Function to run it at 8000--->localhost
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods = ["*"]
)

database_models.Base.metadata.create_all(bind = engine)

@app.get("/welcome")
def greet():
    return"Welcome to the FAST API Implementation Demo..!"

products = [
    # Product(1,"I-Phone","Budget Phone",50000,2),
    # Product(2,"Laptop","Gaming Laptop",89999,3),
    Product(id=1,name="I-Phone",description="Iphone 16 Pro ",price=499,quantity=4),
    Product(id=2,name="Macbook",description="Macbook M4 Chip",price=699,quantity=5),
    Product(id=3,name="Samsung Tablet",description="Samsung Tab S 11",price=799,quantity=1),
    Product(id=4,name="Apple Pencil ",description="Stylus for Ipads",price=259,quantity=2),
]


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Product).count

    if count == 0:
        for product in products :
            db.add (database_models.Product(**product.model_dump()))

        db.commit()

init_db()


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    #DB Query
    # db = session()
    # db.query()
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id: int,db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    # for product in products :
    if db_product:
        return db_product
    return "Products not found"

@app.post("/product")
def add_product(product: Product,db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()    
    # products.append(product)
    return product

@app.put("/products/{id}")
def update_product(id : int , product : Product,db: Session = Depends(get_db)):
        db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
        if db_product:
            db_product.name = product.name
            db_product.description = product.description
            db_product.price = product.price
            db_product.quantity = product.quantity
            db.commit()
            return "Product Updated Successfully.."
        else :
            return " Product Not Found "

@app.delete("/products/{id}")
def delete_product(id : int , db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return " Product deleted Successfully"
    else :
        return "Product Could'nt be deleted"
     


# greet()

# How to run the server

# We will use uvicorn to run the server 

