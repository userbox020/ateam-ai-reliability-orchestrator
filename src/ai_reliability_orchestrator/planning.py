from .models import AgentStep, MissionBrief


class ProductionAIPlanner:
    def build(self, brief: MissionBrief) -> tuple[AgentStep, ...]:
        steps = [
            AgentStep("mission-framing", "Clarify business outcome, user workflow, and risk tolerance."),
            AgentStep("retrieval", "Gather source-grounded context before generation."),
            AgentStep("synthesis", "Generate an implementation-oriented answer from evidence."),
            AgentStep("reliability-evaluation", "Score evidence coverage and flag production risks."),
        ]

        if brief.risk_tolerance == "low":
            steps.append(AgentStep("human-review", "Require human approval before external delivery."))
        else:
            steps.append(AgentStep("guarded-release", "Allow delivery only when confidence clears threshold."))

        return tuple(steps)
