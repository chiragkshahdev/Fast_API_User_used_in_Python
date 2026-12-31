from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Day 18 - Iron Man Suit Status API")

suits = {
    "mark-1": {"name": "Mark I", "power": 40, "status": "Destroyed", "weapon": "Flamethrower"},
    "mark-3": {"name": "Mark III", "power": 75, "status": "Retired", "weapon": "Repulsor Beams"},
    "mark-7": {"name": "Mark VII", "power": 85, "status": "Active", "weapon": "Missiles"},
    "mark-42": {"name": "Mark XLII", "power": 90, "status": "Active", "weapon": "Autonomous Assembly"},
    "mark-50": {"name": "Mark L", "power": 100, "status": "Active", "weapon": "Nanotech Wepones"},
    "mark-85": {"name": "Mark LXXXV", "power": 100, "status": "Destroyed", "weapon": "Infinity Stones Gauntlet"},
}

class SuitUpdate(BaseModel):
    power: int
    status: str

@app.get("/")
def home():
    return {"message": "Welcome to Iron Man Suit Status API", "day": 18, "total_suits": len(suits)}

@app.get("/suits")
def get_all_suits():
    return suits

@app.get("/suits/{suit_id}")
def get_suit(suit_id: str):
    suit = suits.get(suit_id.lower())
    if not suit:
        raise HTTPException(status_code=404, detail="Suit not found. JARVIS could not locate it.")
    return suit

@app.get("/suits/{suit_id}/status")
def get_suit_status(suit_id: str):
    suit = suits.get(suit_id.lower())
    if not suit:
        raise HTTPException(status_code=404, detail="Suit not found")
    if suit["power"] >= 80:
        health = "Excellent"
    elif suit["power"] >= 50:
        health = "Good"
    else:
        health = "Critical"
        return {"suit": suit["name"], "power": suit["power"], "status": suit["status"], "health": health}

@app.put("/suits/{suit_id}")
def update_suit(suit_id: str, data: SuitUpdate):
    suit = suits.get(suit_id.lower())
    if not suit:
        raise HTTPException(status_code=404, detail="Suit not found")
    suit["power"] = data.power
    suit["status"] = data.status
    return {"message": "Suit updated by JARVIS", "suit": suit}        