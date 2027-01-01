from fastapi import FastAPI
from fastapi.responses import JSONResponse, PlainTextResponse, HTMLResponse

app = FastAPI(title="Day 19 - Response Types API")

# 1. Normal JSON Response
@app.get("/")
def home():
    return {"message": "Day 19 - Response Types", "types": ["JSON", "PlainText", "HTML"]}

# 2. HTML Response
@app.get("/html", response_class=HTMLResponse)
def html_page():
    return """
    <html>
        <head>
        <title>Day 19</title>
        </head>
        <body style="font-family: Arial; background: #0f172a; color: white; text-align: center; padding: 40px;">
        <h1 style="color: #38bdf8;">Day 19 - HTML Response</h1>
        <p>This page come from FastAPI, There is no need to write a separate HTML file.</p>
        <p>Iron Man Suit Status: ONLINE </p>
       </body>
       </html> 
    """

# 3. Plain Text Response
@app.get("/plaintext", response_class=PlainTextResponse)
def text_page():
    return "This is a plain text response from FastAPI. No HTML or JSON formatting here!"

# 4. JSON with Status Code
@app.get("/json")
def json_page():
    return JSONResponse(
        content = {"hero": "Iron Man", "suit": "Mark 85", "status": "Online"},
        status_code = 200
    )