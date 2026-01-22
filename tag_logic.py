import re
from collections import Counter

# -----------------------------
# STOPWORDS (English + Hinglish)
# -----------------------------
STOPWORDS = {
    "the", "is", "a", "an", "of", "to", "in", "on", "for", "with",
    "and", "or", "by", "this", "that", "from", "at", "it",
    "hai", "ka", "ki", "ke", "me", "se", "ye", "wo"
}

# -----------------------------------
# CATEGORY → KEYWORDS → TAGS MAPPING
# -----------------------------------
CATEGORY_MAP = {
    "food": {
        "keywords": {
            "food", "spicy", "sweet", "street", "pizza", "burger",
            "chicken", "paneer", "momos", "biryani", "taste", "recipe",
            "cooking", "snacks", "fastfood"
        },
        "tags": {
            "foodie", "streetfood", "foodlover", "foodreels",
            "foodshorts", "tasty", "delicious"
        }
    },

    "education": {
        "keywords": {
            "study", "exam", "learning", "science", "math", "history",
            "facts", "knowledge", "education"
        },
        "tags": {
            "education", "learning", "knowledge", "students"
        }
    },

    "technology": {
        "keywords": {
            "tech", "ai", "mobile", "computer", "software",
            "app", "coding", "python", "internet"
        },
        "tags": {
            "technology", "technews", "ai", "coding"
        }
    },

    "motivation": {
        "keywords": {
            "success", "motivation", "inspire", "life",
            "goal", "mindset", "positive"
        },
        "tags": {
            "motivation", "inspiration", "successmindset"
        }
    },

    "travel": {
        "keywords": {
            "travel", "trip", "journey", "place",
            "tour", "explore", "vacation"
        },
        "tags": {
            "travelgram", "explore", "wanderlust"
        }
    }
}

# -----------------------------
# COMMON VIRAL TAGS (SAFE)
# -----------------------------
COMMON_TAGS = {
    "viral", "trending", "reels", "shorts", "explore", "india"
}

# ==================================================
# MAIN TAG GENERATOR FUNCTION
# ==================================================
def generate_tags(text: str) -> str:
    if not text or len(text.strip()) < 3:
        return "#viral #trending #reels"

    # 1️⃣ Clean text
    text = text.lower()
    words = re.findall(r"[a-z]+", text)

    # 2️⃣ Remove stopwords & very short words
    keywords = [w for w in words if w not in STOPWORDS and len(w) > 2]

    if not keywords:
        return "#viral #trending #reels"

    tags = set()

    # 3️⃣ Base keyword tags
    for word in keywords[:6]:
        tags.add(f"#{word}")

    # 4️⃣ Detect best category using score
    category_scores = {}

    for category, data in CATEGORY_MAP.items():
        matched = set(keywords) & data["keywords"]
        category_scores[category] = len(matched)

    best_category = max(category_scores, key=category_scores.get)

    # 5️⃣ Add category tags ONLY if confidence is good
    if category_scores[best_category] >= 2:
        tags.update(f"#{t}" for t in CATEGORY_MAP[best_category]["tags"])

    # 6️⃣ Add safe viral tags (limited)
    tags.update(f"#{t}" for t in list(COMMON_TAGS)[:4])

    # 7️⃣ Limit final output
    final_tags = list(tags)[:18]

    return ", ".join(final_tags)
