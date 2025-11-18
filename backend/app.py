from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Predictive Tab Manager - Mock Classifier")

# Allow local development and extension requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev: allow all. For production, restrict origins.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TabData(BaseModel):
    url: str
    title: Optional[str] = None

class ClassificationResult(BaseModel):
    context: str
    confidence: float
    message: str
    details: Optional[dict] = None

# Very small mock classifier based on keyword heuristics.
# Replace with a real ML model or an API call to a model server later.

def mock_ml_classify(url: str, title: Optional[str] = None) -> ClassificationResult:
    u = (url or "").lower()
    t = (title or "").lower()

    # Priority by URL keywords
    if any(k in u for k in ["youtube.com", "tiktok.com", "reddit.com", "instagram.com"]):
        return ClassificationResult(
            context="Distracting",
            confidence=0.95,
            message="This looks like a distracting site (social / entertainment). Consider postponing.",
            details={"rule":"url_social"},
        )

    if any(k in u for k in ["github.com", "gitlab.com", "jira", "confluence", "docs.google.com", "slack.com"]):
        return ClassificationResult(
            context="Work-Related",
            confidence=0.9,
            message="This appears work-related. Keep going!",
            details={"rule":"url_work"},
        )

    if any(k in u for k in ["wikipedia.org", "arxiv.org", "scholar.google", "pubmed", "researchgate"]):
        return ClassificationResult(
            context="Research/Neutral",
            confidence=0.9,
            message="This looks like research/learning content.",
            details={"rule":"url_research"},
        )

    # Fallback to title-based heuristics
    if any(k in t for k in ["tutorial", "how to", "guide", "documentation", "api"]):
        return ClassificationResult(
            context="Research/Neutral",
            confidence=0.82,
            message="Title suggests learning or documentation.",
            details={"rule":"title_learning"},
        )

    if any(k in t for k in ["reddit", "tweet", "tweetdeck", "post", "feed"]):
        return ClassificationResult(
            context="Distracting",
            confidence=0.8,
            message="Title suggests a social/feed item. Might be distracting.",
            details={"rule":"title_social"},
        )

    # Conservative default: neutral
    return ClassificationResult(
        context="Research/Neutral",
        confidence=0.6,
        message="No strong signal found. Treat as research/neutral by default.",
        details={"rule":"default"},
    )


@app.post("/classify", response_model=ClassificationResult)
async def classify_tab(data: TabData):
    """Endpoint to classify the given tab (URL + optional title).
    Returns a simple JSON with context, confidence, and actionable message.
    """
    result = mock_ml_classify(data.url, data.title)
    return result


@app.get("/health")
async def health():
    return {"status":"ok"}
