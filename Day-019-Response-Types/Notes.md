## What I Learned:

### 1. FastAPI does not only return JSON
Earlier I thought an API means only JSON. On Day 19. I Learned
that a single FastAPI app can return JSON, HTML, and Plain Text.

**Example:**
'''python
@app.get("/")
def home():
    return {"message": "This is JSON"}

### 2. HTML Response renders a page in the browser

By using 
response_class = HTMLResponse, FastAPI tells the browser that this 
is a page, not plain code. So the tags get rendered instead of being
shown as text.

**Example:**
from fastapi.responses import HTMLResponse

@app.get("/html", response_class = HTMLResponse)
def html_page():
    return "<h1>Day 19 - HTML Response</h1>"

### 3. PlainTextResponse is the simplest response

Use it when you need neither JSON nor design, only plain text.

**Example:**
from fastapi.responses import PlainTextResponse

@app.get("/plaintext", response_class = PlainTextResponse)
def text_page():
    return "This is simple text"

### 4. JSONResponse gives control over the status code

With a normal return, FastAPI sends 200 automatically. 
with JSONRespons, we can set the status code ourselves.

**Example:**
from fastapi.responses import JSONResponse

@app.get("/json")
def json_page():
    return JSONResponse(
        content = {"hero": "Iron Man", "status": "Online"},
        status_code = 200
    )

### Conclusion:
JSON is for Machines, HTML is for Humans, and
FastAPI can serve both from the same app.    