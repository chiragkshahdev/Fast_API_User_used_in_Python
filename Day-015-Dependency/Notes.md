### How Dependency Injection Works:

Dependency Injection means writing common code once 
in a function and reusing it in many routes using Depends().

## Example of main.py coding Here it is 

def pagination(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}

@app.get("/items)
def get_items(paging: dict = Depends(pagination)):
    return paging    

## What I Learned:
- What is Dependency Injection in FastAPI
- How to use Depends()
- How to create reusable dependencies
- Sub-dependencies
- Header Parameters
- Authentication and authorization basics
- 401 Unauthorized and 403 Forbidden errors    

## How to Test in /docs:

- /items?skip=0&limit=2 will give only 2 items
- For /profile, click Try it out and write username:priya
- For /admin/dashboard, write username:rahul for success, priya will give 403 error
