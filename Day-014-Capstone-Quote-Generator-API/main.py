from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random

app = FastAPI(title="Day 14 - Quote Generator API")

# In-memory Database
quotes = [
    {"id": 1, "text": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt", "category": "motivation"},
    {"id": 2, "text": "I can do this all day.", "author": "Captain America", "category": "marvel"},
    {"id": 3, "text": "I am Iron Man.", "author": "Tony Stark", "category": "marvel"},
    {"id": 4, "text": "Success is not final, failure is not fatal.", "author": "Winston Churchill", "category": "motivation"},
    {"id": 5, "text": "The only way to do greate work is to love what you do.", "author": "Steve Jobs", "category": "success"},
]

class Quote(BaseModel):
    text: str
    author: str
    category: str

@app.get("/")
def home():
    return {"message": "Welcome to Quote Generator API - Day 14"}

@app.get("/quotes")
def get_all_quotes():
    return {"total": len(quotes), "quotes": quotes}

@app.get("/quotes/random")
def get_random_quotes():
    return random.choice(quotes)

@app.get("/quotes/category/{category}")
def get_by_category(category: str):
    result = [q for q in quotes if q["category"] == category.lower()]
    if not result:
        raise HTTPException(status_code=404, detail="No quotes for this category")
    return {"catedory": category, "total": len(result), "quotes": result}

@app.get("/quotes/{quote_id}")
def get_quote(quote_id: int):
    for q in quotes:
        if q["id"] == quote_id:
            return q
        raise HTTPException(status_code=404, detail="Quote not found")

@app.post("/quotes")
def add_quote(quote: Quote):
    new_quote = {
        "id": len(quotes) + 1,
        "text": quote.text,
        "author": quote.author,
        "category": quote.category.lower()
    }
    quotes.append(new_quote)
    return {"message": "Quote added successfully", "quote": new_quote}

@app.delete("/quotes/{quote_id}")   
def delete_quotes(quote_id: int):
    for q in quotes:
        if q["id"] == quote_id:
            quotes.remove(q)
            return {"message": "Quote deleted successfully"}
        raise HTTPException(status_code=404, detail="Quote not found")     