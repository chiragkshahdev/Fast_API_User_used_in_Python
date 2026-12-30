from fastapi import FastAPI, Header, Request, HTTPException
from typing import Optional

app = FastAPI(title="Day 16 - Header Parser API")

@app.get("/")
def home():
    return {"message": "Welcome to Header Parser API - Day 16"}

@app.get("/headers")
def get_all_headers(request: Request):
    return {"header": dict(request.headers)}

@app.get("/headers/user-agent")
def get_user_agent(user_agent: Optional[str] = Header(default=None)):
    return {"user_agent": user_agent}

@app.get("/headers/info")
def get_header_info(
    user_agent: Optional[str] = Header(default=None),
    host: Optional[str] = Header(default=None),
    accept_language: Optional[str] = Header(default=None),
    content_type: Optional[str] = Header(default=None),
):
    return {
        "user_agent": user_agent,
        "host": host,
        "accept_language": accept_language,
        "content_type": content_type,
    }

@app.get("/headers/custom")
def get_custom_header(x_custom_header: Optional[str] = Header(default=None)):
    if not x_custom_header:
        raise HTTPException(status_code=400, detail="X_Custom_Header is missing")
    return {"x_custom_header": x_custom_header}

@app.get("/headers/api-key")
def check_api_key(x_api_key: Optional[str] = Header(default=None)):
    if x_api_key != "mysecret123":
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")
    return {"message": "Access granted", "api-key": x_api_key}

@app.post("/headers/echo")
def echo_headers(request: Request):
    return {
        "method": request.method,
        "url": str(request.url),
        "headers": dict(request.headers),
    }