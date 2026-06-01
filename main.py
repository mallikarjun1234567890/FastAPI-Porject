from fastapi import FastAPI, Depends                       
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from models import Product
from database import SessionLocal, engine
import database_models


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods
    allow_headers=["*"],  # Allow all headers
)

database_models.Base.metadata.create_all(bind=engine)

def get_db():
    db=SessionLocal() #open connection
    try:
        yield db  #give it to the function
    finally:
        db.close()  #close after the requets done
            

@app.get("/products")
def get_all_products(db:Session=Depends(get_db)):
    db_products=db.query(database_models.Product).all()
    return db_products


@app.get("/products/{id}")
def get_products(id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        return db_product
    return "product not found"
 

@app.post("/products")
def add_product(product:Product,db:Session=Depends(get_db)):
    db_product=database_models.Product(id=product.id,name=product.name,description=product.description,price=product.price,quantity=product.quantity)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product

     

    
    
 
@app.put("/products/{id}")
def update_product(id:int,product:Product,db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "product updated successfully"
    return "product not found"


@app.delete("/products/{id}") 
def delete_product(id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted"
    return "product not found" 