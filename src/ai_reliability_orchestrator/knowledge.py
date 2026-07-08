from __future__ import annotations

import re

from .models import Evidence


TOKEN_RE = re.compile(r"[a-z0-9]+")


def tokenize(value: str) -> set[str]:
    return set(TOKEN_RE.findall(value.lower()))


class KnowledgeBase:
    def __init__(self, documents: dict[str, str] | None = None) -> None:
        self.documents = documents or default_documents()

    def search(self, query: str, limit: int = 4) -> tuple[Evidence, ...]:
        query_tokens = tokenize(query)
        if not query_tokens:
            return ()

        scored: list[Evidence] = []
        for source, text in self.documents.items():
            tokens = tokenize(text)
            overlap = len(query_tokens & tokens)
            if overlap == 0:
                continue
            score = overlap / max(len(query_tokens), 1)
            scored.append(Evidence(source=source, text=text, score=round(score, 3)))

        return tuple(sorted(scored, key=lambda item: item.score, reverse=True)[:limit])


def default_documents() -> dict[str, str]:
    return {
        "agent-orchestration": (
            "Production agent systems should separate planning, tool execution, memory, "
            "evaluation, and human escalation. Each boundary needs logs and explicit failure modes."
        ),
        "retrieval-reliability": (
            "Retrieval augmented systems need source attribution, coverage checks, stale data detection, "
            "and a fallback path when retrieved context is too weak for confident generation."
        ),
        "enterprise-ai": (
            "Enterprise AI deployments require measurable outcomes, security review, rollout controls, "
            "observability, and integration with existing business workflows."
        ),
        "ml-platforms": (
            "ML platforms operating at scale need repeatable evaluation, telemetry, model routing, "
            "cost tracking, regression tests, and incident response procedures."
        ),
        "business-value": (
            "AI architecture decisions should connect technical tradeoffs to business value, delivery risk, "
            "maintenance cost, and user outcomes."
        ),
    }
