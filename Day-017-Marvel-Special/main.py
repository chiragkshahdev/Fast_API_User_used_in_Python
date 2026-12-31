from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Day 17 - Avengers Character API")

# In-memory database
avengers = [
    {"id": 1, "name": "Iron Man", "real_name": "Tony Stark", "power": "Genius Intellect, Powered Armor", "team": "Avengers", "power_level": 95},
    {"id": 2, "name": "Captain America", "real_name": "Steve Rogers", "power": "Super Soldier, Vibranium Shield", "team": "Avengers", "power_level": 85},
    {"id": 3, "name": "Thor", "real_name": "Thor Odinson", "power": "God of Thunder, Mjolnir", "team": "Avengers", "power_level": 98},
    {"id": 4, "name": "Hulk", "real_name": "Bruce Banner", "power": "Super Strength", "team": "Avengers", "power_level": 97},
    {"id": 5, "name": "Black Widow", "real_name": "Natasha Romanoff", "power": "Master Spy, Martial Arts", "team": "Avengers", "power_level": 80},
    {"id": 6, "name": "Hawkeye", "real_name": "Clint Barton", "power": "Master Archer", "team": "Avengers", "power_level": 78},
]

class Avenger(BaseModel):
    name: str
    real_name: str
    power: str
    team: str = "Avengers"
    power_level: int

@app.get("/")
def home():
    return {"message": "Welcome to Avengers Character API", "Day": 17, "total_heroes": len(avengers)}

@app.get("/avengers")
def get_all_avengers(team: Optional[str] = None):
    if team: 
        return [hero for hero in avengers if hero["team"].lower() == team.lower()]
    return avengers

@app.get("/avengers/{hero_id}")
def get_avenger(hero_id: int):
    for hero in avengers:
        if hero["id"] == hero_id:
            return hero
        raise HTTPException(status_code=404, detail="Avenger not found")

@app.get("/search/{name}")
def search_avenger(name: str):
    result = [hero for hero in avengers if name.lower() in hero["name"].lower()]
    if not result:
        raise HTTPException(status_code=404, detail="No hero found with this name")
    return result

@app.post("/avengers")
def add_avenger(hero: Avenger):
    new_hero = {"id": len(avengers) + 1, **hero.dict()}
    avengers.append(new_hero)
    return {"message": "Avenger added successfully", "hero": new_hero}

@app.delete("/avengers/{hero_id}")
def delete_avenger(hero_id: int):
    for hero in avengers:
        if hero["id"] == hero_id:
            avengers.remove(hero)
            return {"message": f"{hero['name']} removed from Avengers"}
        raise HTTPException(status_code=404, detail="Avenger not found")        