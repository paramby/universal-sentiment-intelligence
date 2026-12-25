from dotenv import load_dotenv
load_dotenv()
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from .models import RecommendRequest, RecommendationResponse
from .engine import SCENARIOS
from .providers import get_provider

app = FastAPI(title="USI Reference Prototype", version="0.4.1",
 description="Model-independent AI-assisted USI research prototype. Not a validated standard or emotion detector.")
WEB_DIR = Path(__file__).resolve().parent.parent / "web"
app.mount("/assets", StaticFiles(directory=WEB_DIR), name="assets")

@app.get("/", include_in_schema=False)
def home(): return FileResponse(WEB_DIR / "index.html")

@app.get("/health")
def health():
    import os
    return {"status":"ok", "prototype":"usi-reference-0.4.1", "provider":os.getenv("USI_ANALYSIS_PROVIDER","rules")}

@app.get("/scenarios")
def scenarios(): return [{"id":key,"description":value["intent"]} for key,value in SCENARIOS.items()]

@app.post("/recommend", response_model=RecommendationResponse)
async def recommend(request: RecommendRequest):
    try:
        return await get_provider().analyse(request)
    except Exception as exc:
        # Do not silently fall back to rules: the UI/API must disclose provider failure.
        raise HTTPException(status_code=502, detail=f"Analysis provider failed: {type(exc).__name__}. Check provider configuration and logs.") from exc
