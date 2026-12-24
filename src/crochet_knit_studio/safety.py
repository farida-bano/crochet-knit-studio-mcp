"""Shared guardrails for a strictly local, draft-only server."""

DRAFT_ONLY_NOTICE = (
    "Draft only: review this result before sharing. This server cannot send messages, "
    "contact customers, take payments, create invoices, or delete data."
)


def draft_response(**payload: object) -> dict[str, object]:
    """Attach the fixed safety boundary to every tool response."""
    return {"draft_only": True, "safety_notice": DRAFT_ONLY_NOTICE, **payload}
