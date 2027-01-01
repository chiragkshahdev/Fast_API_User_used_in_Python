from fastapi import FastAPI, HTTPException, Header
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI(title="Marvel Universe API v1", version="1.0")

# In-memory database
heroes = [
    {"id": 1, "name": "Iron Man", "real_name": "Tony Stark", "power": "Suit Technology", "team": "Avengers"},
    {"id": 2, "name": "Captain America", "real_name": "Steve Rogers", "power": "Super Soldier", "team": "Avengers"},
    {"id": 3, "name": "Thor", "real_name": "Thor Odinson", "power": "God of Thunder", "team": "Avengers"},
    {"id": 4, "name": "Hulk", "real_name": "Bruce Banner", "power": "Gamma Strength", "team": "Avengers"},
    {"id": 5, "name": "Spider Man", "real_name": "Peter Parker", "power": "Spider Sense", "team": "Avengers"},
]

class Hero(BaseModel):
    name: str
    real_name: str
    power: str
    team: str = "Avengers"

# HTML Homepage (Day 19)
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
    <head>
        <title>Marvel Universe API v1</title>
    </head>
    <body style="font-family: Arial; background: #0f172a; color: white; text-align: center; padding: 40px">
        <h1 style="color: #e11d48;>Marvel Universe API v1</h1>
        <p>Milestone 1 of 100 Days of FastAPI</p>
        <p><a href="/docs" style="color: #38bdf8;>Open AI Docs</a>
           <a href="/heroes" style="color: #38bdf8;">View Heroes JSON</a></p>
    </body>    
    </html>
    """    

# JSON API (Day 1-10)
@app.get("/heroes")
def get_heroes(team: str = None):
    if team:
         return [h for h in heroes if h["team"].lower() == team.lower()]
    return {"total": len(heroes), "heroes": heroes}

@app.get("/heroes/{hero_id}")
def get_hero(hero_id: int):
    for hero in heroes:
        if hero["id"] == hero_id:
            return hero
    raise HTTPException(status_code=404, detail="Hero not found")

# POST with Pydantic (Day 11-14)
@app.post("/heroes", status_code=201)
def add_hero(hero: Hero):
    new_hero = {"id": len(heroes) + 1, **hero.model_dump()}
    heroes.append(new_hero)
    return {"message": "Hero added", "hero": new_hero}

@app.delete("/heroes/{hero_id}")
def delete_hero(hero_id: int):
    for hero in heroes:
        if hero["id"] == hero_id:
            heroes.remove(hero)
            return {"message": f"{hero['name']} removed"}
        raise HTTPException(status_code=404, detail="Hero not found")

# Iron Man Suit Status (Day 18)
@app.get("/iron man/suit")
def suit_status():
    return {"suit": "Mark 85", "power": "98%", "status": "Online", "ai": "FRIDAY"}

# Headers (Day 16)
@app.get("/whoami")
def whoami(user_agent: str = Header(None)):
    return {"your_browser": user_agent}    