import re

from .models import (
    RecommendRequest, RecommendationResponse, ResponseHypothesis, PlatformMapping
)

SCENARIOS = {
    "bereavement": {
        "phrases": ["passed away", "has passed away", "died", "funeral", "lost my father", "lost my mother", "loss of my"],
        "emotion": "sadness_or_grief_context",
        "intent": "sharing_loss",
        "hypotheses": [
            ("offer_condolence", 0.88, "BEREAVEMENT_CONTEXT"),
            ("offer_emotional_support", 0.82, "SUPPORT_MAY_BE_APPROPRIATE"),
        ],
        "caveat": "A respectful acknowledgement or no response may also be appropriate."
    },
    "achievement": {
        "phrases": ["promoted", "promotion", "graduated", "graduation", "won the award", "new job", "proud to announce"],
        "emotion": "positive_achievement_context",
        "intent": "sharing_achievement",
        "hypotheses": [
            ("congratulate", 0.88, "ACHIEVEMENT_CONTEXT"),
            ("celebrate", 0.80, "CELEBRATION_MAY_BE_APPROPRIATE"),
            ("appreciate", 0.65, "ACKNOWLEDGEMENT_MAY_BE_APPROPRIATE"),
        ],
        "caveat": "The author's tone and the relationship between people can change what feels appropriate."
    },
    "difficult_health_news": {
        "phrases": ["diagnosed", "diagnosis", "surgery", "chemotherapy", "hospital", "illness", "cancer"],
        "emotion": "potentially_difficult_health_context",
        "intent": "sharing_health_news",
        "hypotheses": [
            ("offer_emotional_support", 0.84, "DIFFICULT_HEALTH_CONTEXT"),
            ("acknowledge", 0.72, "ACKNOWLEDGEMENT_MAY_BE_APPROPRIATE"),
        ],
        "caveat": "Do not assume prognosis, severity, desired support, or the author's feelings."
    },
    "request_for_help": {
        "phrases": ["can anyone help", "need help", "looking for help", "please advise", "does anyone know", "i need support"],
        "emotion": "help_seeking_context",
        "intent": "requesting_assistance",
        "hypotheses": [
            ("offer_practical_help", 0.87, "EXPLICIT_HELP_REQUEST"),
            ("offer_emotional_support", 0.70, "SUPPORT_MAY_BE_USEFUL"),
            ("ask_for_clarification", 0.55, "CLARIFICATION_MAY_HELP"),
        ],
        "caveat": "Only offer help that you are genuinely willing and able to provide."
    },
    "public_issue_discussion": {
        # Require at least one issue-domain signal AND one discussion/invitation signal.
        # This reduces false positives from posts that merely mention UPI or payments.
        "domain_signals": [
            "upi", "transaction charges", "transaction charge", "transaction fee",
            "digital payments", "digital payment", "small shopkeepers",
            "merchant discount rate", "payment infrastructure", "digital-first economy",
            "payment costs", "payment affordability"
        ],
        "discussion_signals": [
            "what's your take", "what is your take", "what do you think",
            "bigger conversation", "raises an important question", "shouldn't",
            "should not", "is it fair", "your opinion", "share your view"
        ],
        "emotion": None,
        "intent": "inviting_public_discussion",
        "hypotheses": [
            ("contribute_to_discussion", 0.84, "OPEN_PUBLIC_DISCUSSION"),
            ("acknowledge", 0.66, "DISCUSSION_ACKNOWLEDGEMENT_MAY_FIT")
        ],
        "caveat": "Do not assume agreement or disagreement. A useful contribution may add evidence, explain a trade-off, or respectfully offer a different perspective; avoid inferring the reader's political or economic position."
    },
    "professional_insight_and_industry_trend": {
        # Detect posts that describe a professional's journey and draw a wider
        # lesson about work, careers, creators, organisations or an industry shift.
        # Require signals from both groups to avoid triggering on generic career words.
        "person_or_career_signals": [
            "journalist", "digital creator", "content creator", "personal brand",
            "professional journey", "professional brand", "independent creator",
            "built an audience", "audience", "followers", "beyond their employer",
            "left the organisation", "left the company", "career"
        ],
        "insight_or_trend_signals": [
            "important shift", "industry", "media industry", "traditionally",
            "today", "bigger lesson", "lesson for professionals", "valuable assets",
            "distribution channels", "relationship with your audience",
            "beyond your employer", "identity of your own", "personal brand"
        ],
        "emotion": None,
        "intent": "sharing_professional_insight",
        "hypotheses": [
            ("appreciate", 0.82, "PROFESSIONAL_INSIGHT_MAY_BE_APPRECIATED"),
            ("acknowledge", 0.70, "PROFESSIONAL_CONTEXT_ACKNOWLEDGEMENT"),
            ("contribute_to_discussion", 0.62, "RELEVANT_PROFESSIONAL_PERSPECTIVE_MAY_FIT")
        ],
        "caveat": "The post discusses a person's professional journey and a broader industry lesson. Do not assume the reader knows, admires or agrees with the person, and do not infer the author's or subject's internal feelings. Acknowledge the insight or add a relevant perspective only if it reflects the user's own view."
    },
    "positive_greeting_goodwill": {
        "phrases": [
            "happy christmas", "merry christmas", "happy holidays", "happy new year",
            "happy learning", "happy birthday", "good morning", "good afternoon",
            "good evening", "best wishes", "warm wishes", "wishing you", "season's greetings",
            "seasons greetings"
        ],
        "emotion": "positive_greeting_or_goodwill_context",
        "intent": "sending_greeting_or_goodwill",
        "hypotheses": [
            ("celebrate", 0.82, "POSITIVE_GREETING_CONTEXT"),
            ("appreciate", 0.68, "GOODWILL_OR_ENCOURAGEMENT"),
            ("acknowledge", 0.62, "FRIENDLY_ACKNOWLEDGEMENT_MAY_FIT")
        ],
        "caveat": "Choose a response that fits your relationship and cultural context; a simple acknowledgement or no response is also fine."
    }
}

PLATFORM_EXAMPLES = {
    "offer_condolence": ("illustrative_mapping", "care_or_support_reaction_or_message"),
    "offer_emotional_support": ("illustrative_mapping", "support_reaction_or_message"),
    "congratulate": ("illustrative_mapping", "celebration_reaction_or_message"),
    "celebrate": ("illustrative_mapping", "celebration_reaction"),
    "appreciate": ("illustrative_mapping", "appreciation_reaction_or_message"),
    "acknowledge": ("illustrative_mapping", "acknowledgement_reaction"),
    "offer_practical_help": ("illustrative_mapping", "offer_help_message"),
    "ask_for_clarification": ("illustrative_mapping", "comment_or_question"),
    "contribute_to_discussion": ("illustrative_mapping", "thoughtful_comment_or_perspective"),
}

def analyse(req: RecommendRequest) -> RecommendationResponse:
    text = req.text.casefold()
    selected = req.scenario_hint
    if selected is None:
        # Public-issue discussion is detected using two independent signal groups.
        public_issue = SCENARIOS["public_issue_discussion"]
        def contains_signal(term: str) -> bool:
            # Match whole words/phrases so "stupid" cannot accidentally match "upi".
            return re.search(r"\b" + re.escape(term) + r"\b", text) is not None

        has_domain_signal = any(contains_signal(term) for term in public_issue["domain_signals"])
        has_discussion_signal = any(contains_signal(term) for term in public_issue["discussion_signals"])
        if has_domain_signal and has_discussion_signal:
            selected = "public_issue_discussion"
        else:
            professional = SCENARIOS["professional_insight_and_industry_trend"]
            has_person_or_career = any(contains_signal(term) for term in professional["person_or_career_signals"])
            has_insight_or_trend = any(contains_signal(term) for term in professional["insight_or_trend_signals"])
            if has_person_or_career and has_insight_or_trend:
                selected = "professional_insight_and_industry_trend"
            else:
                for name, spec in SCENARIOS.items():
                    if "phrases" in spec and any(phrase in text for phrase in spec["phrases"]):
                        selected = name
                        break

    if selected is None:
        return RecommendationResponse(
            content_id=req.content_id,
            detected_scenario=None,
            author_context={
                "interpretation_type": "not_determined",
                "annotations": [],
                "communicative_intents": [],
                "note": "The prototype did not find a supported scenario. It makes no claim about the author's internal state."
            },
            audience_response_hypotheses=[],
            platform_mappings=[],
            recommendation_status="abstained",
            abstention_reason="NO_SUPPORTED_CONTEXT_PATTERN",
            user_control={
                "user_action_required": True,
                "automatic_action_permitted": False,
                "choices": ["choose_manually", "dismiss", "disable_suggestions"]
            },
            prototype_notice="Rule-based demonstration only; not a validated AI prediction."
        )

    spec = SCENARIOS[selected]
    hypotheses = [
        ResponseHypothesis(
            expression_intent=intent,
            confidence=score,
            rationale_code=code,
            caveat=spec["caveat"]
        ) for intent, score, code in spec["hypotheses"]
    ]
    mappings = []
    for h in hypotheses:
        status, action = PLATFORM_EXAMPLES.get(h.expression_intent, ("unsupported", None))
        mappings.append(PlatformMapping(
            expression_intent=h.expression_intent,
            status=status,
            example_action=action
        ))

    annotations = []
    if spec.get("emotion"):
        annotations.append({
            "concept": spec["emotion"],
            "vocabulary": "usi-demo-context-vocabulary-0.1",
            "confidence": 0.70,
            "interpretation_type": "inferred_from_text"
        })
    author_note = (
        "The post appears to invite public discussion. No author emotion is inferred; the system does not assume the author's or reader's position."
        if selected == "public_issue_discussion" else
        "The post describes a professional journey and draws a broader industry or career lesson. No author or subject emotion is inferred; the system does not assume the reader's agreement or personal view."
        if selected == "professional_insight_and_industry_trend" else
        "This is a contextual hypothesis from simple demo rules, not a statement of the author's actual feelings."
    )
    return RecommendationResponse(
        content_id=req.content_id,
        detected_scenario=selected,
        author_context={
            "interpretation_type": "not_determined" if not annotations else "inferred_from_text_pattern",
            "annotations": annotations,
            "communicative_intents": [spec["intent"]],
            "note": author_note
        },
        audience_response_hypotheses=hypotheses,
        platform_mappings=mappings,
        recommendation_status="suggestions_available",
        user_control={
            "user_action_required": True,
            "automatic_action_permitted": False,
            "choices": ["select", "edit", "dismiss", "disable_suggestions"]
        },
        prototype_notice="Rule-based demonstration only; scores are illustrative and are not calibrated probabilities."
    )
