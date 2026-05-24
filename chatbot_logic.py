import random
from datetime import datetime
import requests
import os
# Hugging Face API configuration
HF_API_URL = "https://api-inference.huggingface.co/models/distilbert-base-uncased-finetuned-sst-2-english"
HF_API_TOKEN = os.environ.get("HF_API_TOKEN")


def analyze_sentiment(text):
    """
    Sends text to Hugging Face's sentiment analysis model.
    Returns a tuple: (label, score)
    label is "POSITIVE" or "NEGATIVE"
    score is a confidence number between 0 and 1
    Returns (None, None) if the API call fails.
    """
    if not HF_API_TOKEN:
        return (None, None)
    
    headers = {"Authorization": f"Bearer {HF_API_TOKEN}"}
    payload = {"inputs": text}
    
    try:
        response = requests.post(HF_API_URL, headers=headers, json=payload, timeout=10)
        if response.status_code == 200:
            result = response.json()
            top_result = result[0][0]
            return (top_result["label"], top_result["score"])
        else:
            return (None, None)
    except Exception:
        return (None, None)
# ── Crisis resources ──────────────────────────────────────────────────────────
CRISIS_RESOURCES = {
    "message": (
        "I'm really concerned about what you shared. "
        "Please reach out to a trained professional right now — you are not alone."
    ),
    "lines": [
        {"name": "National Suicide Prevention Lifeline (US)", "contact": "988"},
        {"name": "Crisis Text Line (US)", "contact": "Text HOME to 741741"},
        {"name": "International Association for Suicide Prevention", "contact": "https://www.iasp.info/resources/Crisis_Centres/"},
        {"name": "SAMHSA National Helpline", "contact": "1-800-662-4357"},
    ],
}

# ── Keyword banks ─────────────────────────────────────────────────────────────
CRISIS_WORDS = [
    "suicide", "kill myself", "end my life", "hurt myself", "self harm",
    "want to die", "don't want to live", "no reason to live", "end it all",
    "take my own life",
]

EMOTION_MAP = {
    "sad": [
        "sad", "unhappy", "miserable", "crying", "cry", "tears", "heartbroken",
        "broken", "hopeless", "empty", "numb", "lost",
    ],
    "anxious": [
        "anxious", "anxiety", "nervous", "worried", "worry", "panic", "panicking",
        "scared", "fear", "afraid", "overthinking", "overwhelmed", "dread",
    ],
    "angry": [
        "angry", "anger", "furious", "mad", "frustrated", "rage", "annoyed",
        "irritated", "agitated", "resentful",
    ],
    "stressed": [
        "stressed", "stress", "pressure", "burnout", "exhausted", "drained",
        "overwhelmed", "too much", "can't cope", "falling apart",
    ],
    "lonely": [
        "lonely", "alone", "isolated", "no one", "nobody", "disconnected",
        "left out", "forgotten", "invisible",
    ],
    "tired": [
        "tired", "fatigue", "fatigued", "sleepy", "no energy", "exhausted",
        "can't sleep", "insomnia", "sleep",
    ],
    "happy": [
        "happy", "great", "wonderful", "amazing", "awesome", "fantastic",
        "good", "doing well", "positive", "grateful", "thankful", "blessed",
    ],
    "hopeful": [
        "hopeful", "better", "improving", "progress", "trying", "grateful",
        "motivated", "inspired",
    ],
}

TOPIC_MAP = {
    "work_school": ["work", "job", "boss", "school", "exam", "study", "deadline", "class", "grade", "college"],
    "relationships": ["relationship", "partner", "boyfriend", "girlfriend", "friend", "family", "breakup", "divorce", "fight"],
    "grief": ["grief", "loss", "died", "death", "passed away", "miss", "missing"],
    "sleep": ["sleep", "insomnia", "nightmare", "can't sleep", "awake", "rest"],
    "self_worth": ["worthless", "useless", "failure", "stupid", "hate myself", "not good enough", "shame", "guilt"],
}

# ── Response pools ────────────────────────────────────────────────────────────
VALIDATIONS = {
    "sad": [
        "I hear you. It's okay to feel sad — your feelings are valid.",
        "I'm sorry you're going through that. Sadness can feel really heavy.",
        "Thank you for sharing that with me. It takes courage to open up.",
    ],
    "anxious": [
        "Anxiety is really tough. You're not alone in feeling this way.",
        "That sounds really stressful. Let's take this one breath at a time.",
        "I understand. Anxiety can feel so overwhelming, but it does pass.",
    ],
    "angry": [
        "It makes complete sense that you're angry about that.",
        "Anger can be a signal that something important to you isn't being respected.",
        "I hear your frustration. Those feelings are completely valid.",
    ],
    "stressed": [
        "That sounds like a lot to carry. You're doing the best you can.",
        "Stress builds up — it's important to acknowledge it rather than push through blindly.",
        "I can hear how much pressure you're under right now.",
    ],
    "lonely": [
        "Loneliness is one of the hardest feelings. I'm glad you reached out.",
        "Feeling disconnected from others is really painful. You're not invisible to me.",
        "You don't have to go through this alone.",
    ],
    "tired": [
        "Rest is not a luxury — your body and mind need it.",
        "Being exhausted affects everything. Please be gentle with yourself.",
        "It sounds like you've been running on empty for a while.",
    ],
}

SELF_CARE_TIPS = [
    "Try a short walk — even 5 minutes outside can shift your mood.",
    "Drink a glass of water and sit quietly for two minutes.",
    "Put on one song you love and let yourself just listen.",
    "Write down three small things that happened today, good or neutral.",
    "Step outside and take five slow, deep breaths of fresh air.",
    "Do a quick stretch: reach your arms overhead and hold for 30 seconds.",
    "Text one person you trust — even just to say hello.",
    "Give yourself permission to rest for 15 minutes without guilt.",
    "Make yourself a warm drink and hold the cup with both hands for a moment.",
    "Close your eyes and notice five sounds around you right now.",
]

BREATHING_EXERCISES = [
    {
        "name": "Box Breathing",
        "steps": (
            "Let's try **Box Breathing** together:\n\n"
            "1. Breathe **in** slowly for 4 counts\n"
            "2. **Hold** for 4 counts\n"
            "3. Breathe **out** for 4 counts\n"
            "4. **Hold** for 4 counts\n\n"
            "Repeat this 3–4 times. This technique is used by athletes and first responders to calm the nervous system."
        ),
    },
    {
        "name": "4-7-8 Breathing",
        "steps": (
            "Try **4-7-8 Breathing** — great for anxiety:\n\n"
            "1. Breathe **in** through your nose for 4 counts\n"
            "2. **Hold** your breath for 7 counts\n"
            "3. Exhale slowly through your mouth for 8 counts\n\n"
            "Do this 2–3 times. It activates your body's relaxation response."
        ),
    },
]

GROUNDING_TECHNIQUE = (
    "Let's try the **5-4-3-2-1 Grounding Technique** to bring you back to the present:\n\n"
    "- 👁️ Name **5 things** you can *see*\n"
    "- 🖐️ Name **4 things** you can *touch*\n"
    "- 👂 Name **3 things** you can *hear*\n"
    "- 👃 Name **2 things** you can *smell*\n"
    "- 👅 Name **1 thing** you can *taste*\n\n"
    "Take your time with each one. This helps interrupt anxious thought spirals."
)

JOURNALING_PROMPTS = [
    "Try writing about this: *What is one thing that went okay today, even if small?*",
    "Consider journaling: *What am I feeling right now, and where do I feel it in my body?*",
    "A prompt that might help: *What would I say to a close friend going through the same thing?*",
    "Try writing: *What is one thing I can control today, and one thing I need to let go of?*",
    "Journaling prompt: *What do I need most right now — rest, connection, movement, or something else?*",
]

POSITIVE_RESPONSES = [
    "That's genuinely wonderful to hear! Hold onto that feeling.",
    "I love that! Keep doing more of whatever brought that on.",
    "You deserve to feel good. Celebrate that, even quietly.",
    "That's great news! What do you think contributed to feeling this way?",
]

TOPIC_RESPONSES = {
    "work_school": "Work and school stress are really common but that doesn't make them any less exhausting. What part of it is weighing on you most?",
    "relationships": "Relationship struggles — whether with friends, family, or partners — can affect everything. Would you like to talk more about what's going on?",
    "grief": "Grief doesn't follow a schedule, and there's no 'right' way to feel it. I'm so sorry for your loss. I'm here to listen.",
    "sleep": "Sleep problems and mental health are closely linked — they feed each other. Have you been able to rest at all?",
    "self_worth": "Those thoughts about yourself sound really painful. I want you to know that what you're thinking about yourself is not the truth about your worth.",
}

FOLLOW_UPS = [
    "Would you like a self-care tip, a breathing exercise, or a grounding technique?",
    "Is there anything specific you'd like help with right now?",
    "I'm here. Would it help to talk more about what's going on?",
    "Sometimes just naming what we feel helps. Is there more you want to share?",
]

FALLBACK_RESPONSES = [
    "I want to make sure I understand. Could you tell me a little more about what's going on?",
    "I'm here and I'm listening. What's on your mind?",
    "Thank you for talking to me. Can you share a bit more about how you're feeling?",
    "I hear you. Would you like to tell me more?",
]

HELP_TEXT = (
    "Here's what I can help with:\n\n"
    "- 💬 **Listen** to how you're feeling\n"
    "- 🌿 **Self-care tips** when you're stressed or low\n"
    "- 🫁 **Breathing exercises** for anxiety or panic\n"
    "- 🌱 **Grounding techniques** to feel present\n"
    "- 📓 **Journaling prompts** for reflection\n"
    "- 🆘 **Crisis resources** if things feel urgent\n\n"
    "Just talk to me naturally — or type:\n"
    "`breathe` · `ground` · `tip` · `journal` · `help` · `bye`"
)


# ── Core logic ────────────────────────────────────────────────────────────────

def detect_crisis(text: str) -> bool:
    return any(phrase in text for phrase in CRISIS_WORDS)


def detect_emotion(text: str) -> str | None:
    for emotion, words in EMOTION_MAP.items():
        if any(w in text for w in words):
            return emotion
    return None


def detect_topic(text: str) -> str | None:
    for topic, words in TOPIC_MAP.items():
        if any(w in text for w in words):
            return topic
    return None


def get_response(user_input: str, session: dict) -> dict:
    """
    Returns a dict:
      {
        "text": str,         # main bot message (may contain markdown)
        "is_crisis": bool,   # True → show crisis resources on frontend
        "resources": list,   # populated when is_crisis=True
        "mood": str|None,    # detected emotion label
      }
    """
    raw = user_input.lower().strip()
    result = {"text": "", "is_crisis": False, "resources": [], "mood": None}

    if not raw:
        result["text"] = "I didn't catch that — feel free to type anything."
        return result

    # ── 1. Crisis ──────────────────────────────────────────────────────────────
    if detect_crisis(raw):
        result["is_crisis"] = True
        result["text"] = CRISIS_RESOURCES["message"]
        result["resources"] = CRISIS_RESOURCES["lines"]
        session["crisis_flagged"] = True
        return result

    # ── 2. Commands ───────────────────────────────────────────────────────────
    if raw in ("bye", "exit", "quit"):
        result["text"] = "Take care of yourself. Remember — it's okay to ask for help anytime. Goodbye 💙"
        result["end_session"] = True
        return result

    if raw in ("help", "what can you do", "menu"):
        result["text"] = HELP_TEXT
        return result

    if raw in ("breathe", "breathing", "breath", "breathe with me"):
        ex = random.choice(BREATHING_EXERCISES)
        result["text"] = ex["steps"]
        return result

    if raw in ("ground", "grounding", "grounded", "5-4-3-2-1"):
        result["text"] = GROUNDING_TECHNIQUE
        return result

    if raw in ("tip", "tips", "self care", "self-care", "suggestion"):
        result["text"] = "Here's something that might help:\n\n" + random.choice(SELF_CARE_TIPS)
        return result

    if raw in ("journal", "journaling", "prompt", "write"):
        result["text"] = random.choice(JOURNALING_PROMPTS)
        return result

    # ── 3. Greetings ──────────────────────────────────────────────────────────
    if any(g in raw for g in ("hello", "hi ", "hey", "hi!", "hi there", "howdy")) or raw in ("hi", "hey"):
        hour = datetime.now().hour
        time_greeting = "Good morning" if hour < 12 else ("Good afternoon" if hour < 17 else "Good evening")
        result["text"] = f"{time_greeting}! I'm really glad you stopped by. How are you feeling today?"
        return result

    # ── 4. Emotion detection ──────────────────────────────────────────────────
    emotion = detect_emotion(raw)
    topic = detect_topic(raw)
    result["mood"] = emotion

    if emotion in ("happy", "hopeful"):
        result["text"] = random.choice(POSITIVE_RESPONSES)
        return result

    if emotion and emotion in VALIDATIONS:
        parts = [random.choice(VALIDATIONS[emotion])]

        # Add topic-specific context if detected
        if topic:
            parts.append(TOPIC_RESPONSES[topic])

        # Offer a coping tool
        tool = random.choice(["tip", "breathe", "ground", "journal"])
        tool_text = {
            "tip": f"Would a self-care suggestion help? Just type **`tip`**.",
            "breathe": f"A breathing exercise might help right now — type **`breathe`** anytime.",
            "ground": f"If things feel overwhelming, a grounding technique can help — type **`ground`**.",
            "journal": f"Sometimes writing it out helps — type **`journal`** for a reflection prompt.",
        }[tool]
        parts.append(tool_text)
        result["text"] = "\n\n".join(parts)
        return result

    # ── 5. Topic without clear emotion ────────────────────────────────────────
    if topic:
        result["text"] = TOPIC_RESPONSES[topic]
        return result

    # ── 6. Affirmative / short acknowledgement ────────────────────────────────
    if raw in ("ok", "okay", "fine", "sure", "thanks", "thank you", "noted", "alright"):
        result["text"] = "I'm here whenever you're ready to share more. 💙"
        return result

    # ── 7. Fallback ───────────────────────────────────────────────────────────
    # Track consecutive fallbacks and offer coping menu after 2
    session["fallback_count"] = session.get("fallback_count", 0) + 1
    if session["fallback_count"] >= 2:
        session["fallback_count"] = 0
        result["text"] = (
            "I want to make sure I'm being helpful. You can type:\n\n"
            "**`breathe`** · **`ground`** · **`tip`** · **`journal`** · **`help`**\n\n"
            "Or just keep talking — I'm listening."
        )
    else:
        result["text"] = random.choice(FALLBACK_RESPONSES)

    return result
