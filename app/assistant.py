"""A free, deterministic support assistant powered by a small knowledge base."""

KNOWLEDGE_BASE = [
    {
        "keywords": ("price", "cost", "pricing", "how much"),
        "answer": "Our demo plan is free. Contact the team for a tailored business quote.",
    },
    {
        "keywords": ("shipping", "delivery", "arrive", "dispatch"),
        "answer": "Demo orders are not shipped. In a real store, connect this answer to live order data.",
    },
    {
        "keywords": ("return", "refund", "money back"),
        "answer": "Our demo policy allows return requests within 30 days. A team member must approve refunds.",
    },
    {
        "keywords": ("human", "person", "agent", "support"),
        "answer": "I’m handing this conversation to a human support teammate.",
        "handoff": True,
    },
    {
        "keywords": ("hello", "hi", "hey", "good morning"),
        "answer": "Hello! Welcome to LeadFlow AI. How can I help you today?",
    },
]

FALLBACK = (
    "I’m not fully sure about that. I’ve flagged your message for a human "
    "teammate so you can get an accurate answer."
)

def generate_reply(message: str):
    normalized = " ".join(message.lower().strip().split())
    if not normalized:
        return FALLBACK, "needs_human"

    for item in KNOWLEDGE_BASE:
        if any(keyword in normalized for keyword in item["keywords"]):
            status = "needs_human" if item.get("handoff") else "bot_replied"
            return item["answer"], status

    return FALLBACK, "needs_human"
