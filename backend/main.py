import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

FACT_URL = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"


@app.get("/fact")
def get_fact():
    try:
        response = requests.get(FACT_URL, timeout=5)
        response.raise_for_status()
        return {"fact": response.json()["text"]}
    except (requests.RequestException, KeyError, ValueError):
        raise HTTPException(status_code=502, detail="Could not fetch a fact.")
