from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from data_handler import router as data_router

app = FastAPI()

# Include API router with prefix
app.include_router(data_router, prefix="/api/v1")

# Root route with styled HTML
@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
      <head>
        <title>CAG System</title>
        <style>
          body { display: flex; justify-content: center; align-items: center; height: 100vh; flex-direction: column; font-family: Arial; }
          a { margin-top: 20px; font-size: 18px; text-decoration: none; color: blue; }
        </style>
      </head>
      <body>
        <h1>CAG System</h1>
        <a href="/docs">Go to Swagger Docs</a>
      </body>
    </html>
    """
