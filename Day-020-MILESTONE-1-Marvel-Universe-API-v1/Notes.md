## What I Learned

## 1. A real API is a combination of small concepts

Path params, query params, pydantic models, status codes, and HTML/JSON
responses all work together in one app.

## Example:

@app.get("/heroes/{hero_id}")
def get_hero(hero_id: int):
    ...

## 2. Error handling makes an API professional

Instead of crashing, return a clean 404 message.

## Example:

raise HTTPException(status_code=404, detail="Hero not found")

## 3. One app, two audiences

/ serves an HTML page for humans, / heros serves
JSON for machines.