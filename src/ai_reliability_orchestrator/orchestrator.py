from __future__ import annotations

from .knowledge import KnowledgeBase, tokenize
from .models import Evaluation, MissionBrief, OrchestrationResult
from .planning import ProductionAIPlanner


class ReliabilityOrchestrator:
    def __init__(self, knowledge: KnowledgeBase | None = None, confidence_threshold: float = 0.68) -> None:
        self.knowledge = knowledge or KnowledgeBase()
        self.planner = ProductionAIPlanner()
        self.confidence_threshold = confidence_threshold

    def run(self, brief: MissionBrief) -> OrchestrationResult:
        plan = self.planner.build(brief)
        evidence = self.knowledge.search(f"{brief.goal} {brief.audience}")
        answer = self._synthesize(brief, evidence)
        evaluation = self._evaluate(brief, evidence, answer)
        return OrchestrationResult(plan=plan, evidence=evidence, answer=answer, evaluation=evaluation)

    def _synthesize(self, brief: MissionBrief, evidence) -> str:
        if not evidence:
            return (
                f"For {brief.audience}, I would pause generation because the brief lacks enough "
                "source-grounded context for a production recommendation."
            )

        source_list = ", ".join(item.source for item in evidence)
        return (
            f"For {brief.audience}, deliver the mission by turning '{brief.goal}' into a guarded AI workflow: "
            "frame the business outcome, retrieve source-grounded context, synthesize an answer, evaluate "
            f"coverage and risk, then escalate when confidence is low. Evidence used: {source_list}."
        )

    def _evaluate(self, brief: MissionBrief, evidence, answer: str) -> Evaluation:
        query_tokens = tokenize(brief.goal)
        evidence_tokens = set().union(*(tokenize(item.text) for item in evidence)) if evidence else set()
        answer_tokens = tokenize(answer)

        evidence_coverage = len(query_tokens & evidence_tokens) / max(len(query_tokens), 1)
        answer_coverage = len(query_tokens & answer_tokens) / max(len(query_tokens), 1)
        confidence = round((evidence_coverage * 0.65) + (answer_coverage * 0.35), 3)

        risk_flags: list[str] = []
        if len(evidence) < 2:
            risk_flags.append("insufficient-evidence")
        if evidence_coverage < 0.35:
            risk_flags.append("weak-retrieval-coverage")
        if brief.risk_tolerance == "low" and confidence < 0.85:
            risk_flags.append("low-risk-tolerance-review-required")

        requires_human_review = confidence < self.confidence_threshold or bool(risk_flags)
        return Evaluation(
            confidence=confidence,
            evidence_coverage=round(evidence_coverage, 3),
            risk_flags=tuple(risk_flags),
            requires_human_review=requires_human_review,
        )
