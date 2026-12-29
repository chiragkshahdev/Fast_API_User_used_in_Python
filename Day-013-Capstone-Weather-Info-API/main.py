from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Day 13 - Weather Info API")

# Dummy Database
weather_db = {
    "mumbai": {"city": "Mumbai", "temp": 29, "condition": "Sunny", "humidity": 65},
    "delhi": {"city": "Delhi", "temp": 18, "condition": "foggy", "humidity": 80},
    "bangalore": {"city": "Bangalore", "temp": 24, "condition": "Cloudy", "humidity": 70},
    "virar": {"city": "Virar", "temp": 30, "condition": "Sunny", "humidity": 68},
}

class Weather(BaseModel):
    city: str
    temp: float
    condition: str
    humidity: int

@app.get("/")
def home(): 
    return {"message": "Welcome to Weather Info API"}

# Weather of all the Cities
@app.get("/weather")
def grt_all_weather():
    return list(weather_db.values())

# Weather of One City
@app.get("/weather/{city}")
def get_weather(city: str):
    city = city.lower()
    if city not in weather_db:
        raise HTTPException(status_code=404, detail="City not found")
    return weather_db[city]

# Add a New City
@app.post("/weather")
def add_weather(weather: Weather):
    weather_db[weather.city.lower()] = weather.model_dump()
    return {"message": "Weather added Successfully", "data": weather}

# Delete City
@app.post("/weather/{city}")
def delete_weather(city: str):
    city = city.lower()   
    if city not in weather_db:
        raise HTTPException(status_code=404, detail="City not found")
    del weather_db[city]
    return {"message": f"{city} deleted successfully"}