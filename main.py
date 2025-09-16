from fastapi import FastAPI
from routers import embedding

app = FastAPI()


app.include_router(embedding.router, prefix="/embed", tags=["embed"])

@app.get("/")
async def root():
    return {"aliveCheck"}
