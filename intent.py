
def detect_intent(text):

    text = text.lower()

    greeting_words = ["hi", "hello", "hey"]
    pricing_words = ["price", "pricing", "plan", "cost"]
    high_intent_words = ["buy", "subscribe", "sign up", "try", "purchase"]

    if any(word in text for word in greeting_words):
        return "greeting"

    if any(word in text for word in pricing_words):
        return "pricing"

    if any(word in text for word in high_intent_words):
        return "high_intent"

    return "general"
