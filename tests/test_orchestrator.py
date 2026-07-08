from ai_reliability_orchestrator import KnowledgeBase, MissionBrief, ReliabilityOrchestrator


def test_orchestrator_produces_guarded_ai_workflow() -> None:
    result = ReliabilityOrchestrator().run(
        MissionBrief(
            goal="Deploy an enterprise AI retrieval workflow with evaluation and human escalation",
            audience="CTO",
            risk_tolerance="medium",
        )
    )

    assert len(result.plan) == 5
    assert result.evidence
    assert "evaluate" in result.answer.lower()
    assert result.evaluation.confidence >= 0.35


def test_low_risk_tolerance_triggers_review_gate() -> None:
    result = ReliabilityOrchestrator().run(
        MissionBrief(
            goal="Launch an AI agent for regulated support operations",
            audience="operations leader",
            risk_tolerance="low",
        )
    )

    assert result.plan[-1].name == "human-review"
    assert result.evaluation.requires_human_review is True
    assert "low-risk-tolerance-review-required" in result.evaluation.risk_flags


def test_weak_knowledge_base_flags_insufficient_evidence() -> None:
    knowledge = KnowledgeBase({"unrelated": "frontend styling and color palette decisions"})
    result = ReliabilityOrchestrator(knowledge=knowledge).run(
        MissionBrief(
            goal="Build a retrieval evaluation platform for AI reliability",
            audience="founder",
            risk_tolerance="medium",
        )
    )

    assert result.evaluation.requires_human_review is True
    assert "insufficient-evidence" in result.evaluation.risk_flags
