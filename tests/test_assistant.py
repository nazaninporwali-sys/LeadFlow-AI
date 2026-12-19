from app.assistant import generate_reply

def test_pricing_question_gets_pricing_answer():
    reply, status = generate_reply("How much does it cost?")
    assert "free" in reply.lower()
    assert status == "bot_replied"

def test_human_request_is_escalated():
    reply, status = generate_reply("I want to speak to a human")
    assert "human" in reply.lower()
    assert status == "needs_human"

def test_unknown_question_is_escalated():
    reply, status = generate_reply("Can you explain quantum physics?")
    assert status == "needs_human"
    assert "not fully sure" in reply.lower()
