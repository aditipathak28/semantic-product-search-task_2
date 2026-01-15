import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))



import json
from app.database import SessionLocal
from app.models import Product
from app.embeddings import get_embedding
from app.vector_store import add_embedding

db = SessionLocal()

with open("data/products.json") as f:
    products = json.load(f)

for p in products:
    product = Product(**p)
    db.add(product)
    db.commit()
    db.refresh(product)

    embedding = get_embedding(product.description)
    add_embedding(embedding, product.id)

print("✅ Products seeded successfully")
