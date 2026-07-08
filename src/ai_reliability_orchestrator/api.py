from fastapi import FastAPI
from pydantic import BaseModel, Field

from .models import MissionBrief
from .orchestrator import ReliabilityOrchestrator


class MissionRequest(BaseModel):
    goal: str = Field(min_length=10)
    audience: str = Field(min_length=3)
    risk_tolerance: str = Field(default="medium", pattern="^(low|medium|high)$")


app = FastAPI(title="AI Reliability Orchestrator")
orchestrator = ReliabilityOrchestrator()


@app.post("/missions")
def run_mission(request: MissionRequest):
    result = orchestrator.run(
        MissionBrief(
            goal=request.goal,
            audience=request.audience,
            risk_tolerance=request.risk_tolerance,  # type: ignore[arg-type]
        )
    )
    return {
        "plan": [step.__dict__ for step in result.plan],
        "evidence": [item.__dict__ for item in result.evidence],
        "answer": result.answer,
        "evaluation": result.evaluation.__dict__,
    }
