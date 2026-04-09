from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn
import uuid
from agent import process_query

app = FastAPI(title="StepScan Foot Pressure Multi-Agent API")

# Allow all origins (fixes CORS for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalysisRequest(BaseModel):
    user_id: str
    session_id: Optional[str] = None
    message: str

class AnalysisResponse(BaseModel):
    session_id: str
    response: str

@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_foot_pressure(request: AnalysisRequest):
    session_id = request.session_id or str(uuid.uuid4())
    response_text = await process_query(
        user_id=request.user_id,
        session_id=session_id,
        user_message=request.message
    )
    return AnalysisResponse(session_id=session_id, response=response_text)

@app.get("/health")
async def health_check():
    return {"status": "StepScan is healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)