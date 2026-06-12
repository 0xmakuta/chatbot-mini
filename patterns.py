# Extended pattern matching utilities
import re

CONVERSATION_PATTERNS = {
    "greeting": r"hello|hi|hey|greetings|good morning|good evening",
    "farewell": r"bye|goodbye|see you|quit|exit|leave",
    "question": r"what is|how does|why|when|where|who|explain|tell me",
    "emotion_positive": r"happy|excited|great|awesome|love|wonderful|amazing",
    "emotion_negative": r"sad|angry|frustrated|annoyed|upset|worried|confused",
    "request": r"help|assist|can you|please|i need|i want|would you",
}

def classify_intent(text):
    """Classify user intent from text."""
    text_lower = text.lower()
    intents = []
    for intent, pattern in CONVERSATION_PATTERNS.items():
        if re.search(pattern, text_lower):
            intents.append(intent)
    return intents or ["general"]
