from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="Textbook AI API")

@app.get("/health", response_class=JSONResponse)
def health_check():
    return JSONResponse(content={"status": "ok"})