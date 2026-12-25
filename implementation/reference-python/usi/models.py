from typing import Literal, Optional
from pydantic import BaseModel, Field

class RecommendRequest(BaseModel):
    content_id: str = Field(default="urn:usi:demo:post")
    text: str = Field(min_length=1, max_length=5000)
    language: str = Field(default="en", min_length=2, max_length=20)
    scenario_hint: Optional[Literal[
        "bereavement", "achievement", "difficult_health_news", "request_for_help", "positive_greeting_goodwill", "public_issue_discussion", "professional_insight_and_industry_trend"
    ]] = None

class EmotionAnnotation(BaseModel):
    concept: str
    vocabulary: str
    confidence: float = Field(ge=0, le=1)
    interpretation_type: Literal["inferred_from_text", "author_provided"]

class ResponseHypothesis(BaseModel):
    expression_intent: str
    confidence: float = Field(ge=0, le=1)
    rationale_code: str
    caveat: str

class PlatformMapping(BaseModel):
    expression_intent: str
    status: Literal["illustrative_mapping", "unsupported"]
    example_action: Optional[str] = None

class RecommendationResponse(BaseModel):
    usi_version: str = "0.1-draft"
    content_id: str
    detected_scenario: Optional[str]
    author_context: dict
    audience_response_hypotheses: list[ResponseHypothesis]
    platform_mappings: list[PlatformMapping]
    recommendation_status: Literal["suggestions_available", "abstained"]
    abstention_reason: Optional[str] = None
    user_control: dict
    prototype_notice: str
