from dataclasses import dataclass, field
from typing import Literal


RiskTolerance = Literal["low", "medium", "high"]


@dataclass(frozen=True)
class MissionBrief:
    goal: str
    audience: str
    risk_tolerance: RiskTolerance = "medium"


@dataclass(frozen=True)
class Evidence:
    source: str
    text: str
    score: float


@dataclass(frozen=True)
class AgentStep:
    name: str
    purpose: str


@dataclass(frozen=True)
class Evaluation:
    confidence: float
    evidence_coverage: float
    risk_flags: tuple[str, ...] = field(default_factory=tuple)
    requires_human_review: bool = False


@dataclass(frozen=True)
class OrchestrationResult:
    plan: tuple[AgentStep, ...]
    evidence: tuple[Evidence, ...]
    answer: str
    evaluation: Evaluation
