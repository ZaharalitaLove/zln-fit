from pathlib import Path

from fastapi import FastAPI,HTTPException
from fastapi.staticfiles import StaticFiles

from app.core.geometry import card_homography, width_mm
from app.core.sizing import load_chart, recommend
from app.schemas import RecommendRequest

BASE = Path(__file__).parent
CHART = load_chart(BASE / "data"/ "size_chart.json")

BIAS_FACTOR = 1.0 #set after validation 

app = FastAPI(title="ZLN Fit")

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/size-chart")
def size_chart():
    return CHART

@app.post("/api/recommend")
def recommend_sizes(req: RecommendRequest):
    try:
        H = card_homography(req.card_corners)
    except ValueError as exp:
        raise HTTPException(status_code=422, detail=str(exp))
    results = []

    for finger,(left,right) in req.nails.items():
        w = width_mm(H, left,right,BIAS_FACTOR)
        r = recommend(w,CHART)
        results.append(
            {"finger":finger, "width": round(w,1), "size": r.size, "confidence": r.confidence, "note": r.note}
        )
    return{"results":results,"policy": CHART.get("policy", "round_up")}

app.mount("/", StaticFiles(directory=BASE / "static", html=True), name="static")