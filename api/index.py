import os
import sys
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from src.engine.game import GameEngine

DATASET_PATH = os.path.join(BASE_DIR, "data", "nobel_laureates.json")
PUBLIC_DIR = os.path.join(BASE_DIR, "public")
STATIC_DIR = os.path.join(PUBLIC_DIR, "static")

app = FastAPI(title="Nobel Higher-Lower API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

engine = GameEngine(data_path=DATASET_PATH)


class EvaluationRequest(BaseModel):
    scientist_a_id: int
    scientist_b_id: int
    choice: str
    lang: str = "en"


@app.get("/api/laureates")
def get_laureates(lang: str = Query("en", pattern="^(en|pt)$")):
    return engine.get_all_laureates(lang=lang)


@app.get("/api/game/pair")
def get_pair(lang: str = Query("en", pattern="^(en|pt)$")):
    candidate_a, candidate_b = engine.get_random_pair(lang=lang)
    return {"candidate_a": candidate_a, "candidate_b": candidate_b}


@app.get("/api/game/challenger")
def get_challenger(
    current_id: int,
    lang: str = Query("en", pattern="^(en|pt)$")
):
    return engine.get_next_challenger(current_id=current_id, lang=lang)


@app.post("/api/game/check")
def evaluate_choice(payload: EvaluationRequest):
    try:
        result = engine.evaluate_answer(
            scientist_a_id=payload.scientist_a_id,
            scientist_b_id=payload.scientist_b_id,
            choice=payload.choice,
            lang=payload.lang
        )
        return result
    except ValueError as err:
        raise HTTPException(status_code=400, detail=str(err))


# --- MOUNT DE ARQUIVOS ESTÁTICOS (ORDEM CORRETA) ---
# 1. Sirva a pasta static primeiro
if os.path.exists(STATIC_DIR):
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# 2. Sirva a raiz da public por último
if os.path.exists(PUBLIC_DIR):
    app.mount("/", StaticFiles(directory=PUBLIC_DIR, html=True), name="public")