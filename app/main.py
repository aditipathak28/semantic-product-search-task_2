from app.embeddings import get_embedding
from app.vector_store import add_embedding


from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import SessionLocal, engine
from .models import Product
from .schemas import ProductCreate
from .embeddings import get_embedding
from .vector_store import add_embedding, search_embedding
from .agent import rewrite_query

Product.metadata.create_all(bind=engine)

def load_vectors_from_db():
    db = SessionLocal()
    products = db.query(Product).all()

    for product in products:
        embedding = get_embedding(product.description)
        add_embedding(embedding, product.id)

    db.close()


app = FastAPI(
    title="AI-Powered Semantic Product Search",
    description="Semantic search engine for products using embeddings and vector similarity",
    version="1.0.0"
)


load_vectors_from_db()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/product")
def add_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    embedding = get_embedding(product.description)
    add_embedding(embedding, db_product.id)

    return db_product

@app.get("/search")
def search(query: str, db: Session = Depends(get_db)):
    refined = rewrite_query(query)
    embedding = get_embedding(refined)

    ids = search_embedding(embedding)
    products = db.query(Product).filter(Product.id.in_(ids)).all()

    return {
        "original_query": query,
        "rewritten_query": refined,
        "results": products
    }
