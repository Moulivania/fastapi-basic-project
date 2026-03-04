from fastapi import Depends, FastAPI
from models import product
from database import engine
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import sessionLocal as session
import database_models
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
    )
database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return {"message": "Hello World"}

products = [
    {"id":1,"name":"Laptop","price":999.99,"description":"A high-performance laptop","quantity":10},
    {"id":2,"name":"Smartphone","price":499.99,"description":"A modern smartphone","quantity":25},
]
#Dependency to get DB session
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
def init_db():
    db = session()
    count=db.query(database_models.product).count()
    if count==0:
        for p in products:
            db.add(database_models.product(**p.model_dump()))
        db.commit() 
@app.get("/products")
def get_products(db:Session = Depends(get_db)):
    return db.query(database_models.product).all()

@app.get("/products/{id}")
def get_product(id: int, db:Session = Depends(get_db)):
    db_product = db.query(database_models.product).filter(database_models.product.id == id).first()
    if db_product is None:
        return {"message": "Product not found"}
    return db_product

#filter is the where clause in sql and first is the one which will return the first result of the query     
@app.post("/products")
def create_product(product: product, db:Session = Depends(get_db)):
    db.add(database_models.product(**product.model_dump()))
    db.commit()
    return product


@app.put("/products/{id}")
def update_product(id: int, updated_product: product, db:Session = Depends(get_db)):
    product = db.query(database_models.product).filter(database_models.product.id == id).first()
    if not product:
        return {"message": "Product not found"}
    for key, value in updated_product.dict().items():
        setattr(product, key, value)
    db.commit()
    return {"message": "Product updated successfully"}

@app.delete("/products/{id}")
def delete_product(id: int, db:Session = Depends(get_db)):
    db_product = db.query(database_models.product).filter(database_models.product.id == id).first()
    if db_product :
        db.delete(db_product)
        db.commit()
        return {"message": "Product deleted successfully"}  
    return {"message": "Product not found"}
