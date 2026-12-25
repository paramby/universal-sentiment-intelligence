from usi.engine import analyse
from usi.models import RecommendRequest

def test_bereavement_returns_condolence_and_no_auto_action():
    result = analyse(RecommendRequest(text="My father passed away yesterday."))
    assert result.detected_scenario == "bereavement"
    assert result.audience_response_hypotheses[0].expression_intent == "offer_condolence"
    assert result.user_control["automatic_action_permitted"] is False

def test_unknown_context_abstains():
    result = analyse(RecommendRequest(text="The sky is blue today."))
    assert result.recommendation_status == "abstained"
    assert result.abstention_reason == "NO_SUPPORTED_CONTEXT_PATTERN"

def test_health_context_does_not_assume_prognosis():
    result = analyse(RecommendRequest(text="I have been diagnosed and need time."))
    assert result.detected_scenario == "difficult_health_news"
    assert "Do not assume prognosis" in result.audience_response_hypotheses[0].caveat


def test_happy_christmas_happy_learning_is_recognised():
    result = analyse(RecommendRequest(text="Happy Christmas, Happy Learning!"))
    assert result.detected_scenario == "positive_greeting_goodwill"
    intents = {h.expression_intent for h in result.audience_response_hypotheses}
    assert {"celebrate", "appreciate", "acknowledge"}.issubset(intents)
    assert result.recommendation_status == "suggestions_available"
    assert result.user_control["automatic_action_permitted"] is False


def test_greeting_scenario_can_be_selected_manually():
    result = analyse(RecommendRequest(text="A friendly note", scenario_hint="positive_greeting_goodwill"))
    assert result.detected_scenario == "positive_greeting_goodwill"
    assert result.recommendation_status == "suggestions_available"


def test_upi_transaction_charges_post_is_public_issue_discussion():
    text = ("Is UPI really free for everyone? Ashneer Grover raises an important question "
            "about transaction charges. Why should small shopkeepers bear additional costs? "
            "Shouldn't digital payments become more affordable and accessible? "
            "A bigger conversation. What's your take?")
    result = analyse(RecommendRequest(text=text))
    assert result.detected_scenario == "public_issue_discussion"
    intents = {h.expression_intent for h in result.audience_response_hypotheses}
    assert intents == {"contribute_to_discussion", "acknowledge"}
    assert result.author_context["annotations"] == []
    assert result.author_context["interpretation_type"] == "not_determined"
    assert "does not assume" in result.author_context["note"]
    assert result.user_control["automatic_action_permitted"] is False


def test_public_issue_post_does_not_assume_agreement():
    result = analyse(RecommendRequest(text="UPI transaction charges are being discussed. What's your take?"))
    intents = {h.expression_intent for h in result.audience_response_hypotheses}
    assert "contribute_to_discussion" in intents
    assert "agree_or_endorse" not in intents


def test_mention_of_upi_without_discussion_invitation_does_not_force_scenario():
    result = analyse(RecommendRequest(text="I used UPI to pay for groceries today."))
    assert result.recommendation_status == "abstained"


def test_public_issue_scenario_can_be_selected_manually():
    result = analyse(RecommendRequest(text="A public question", scenario_hint="public_issue_discussion"))
    assert result.detected_scenario == "public_issue_discussion"
    assert result.recommendation_status == "suggestions_available"


def test_upi_detector_uses_word_boundaries():
    result = analyse(RecommendRequest(text="That movie was stupid. What do you think?"))
    assert result.detected_scenario is None
    assert result.recommendation_status == "abstained"


def test_professional_journey_and_industry_insight_post_is_recognised():
    text = ("He left a leading news organisation. Today, his personal brand has built an audience "
            "bigger than the organisation's Instagram following. Journalist and digital creator "
            "Shubhankar Mishra is making headlines after reportedly crossing Aaj Tak's Instagram "
            "follower count. After leaving Aaj Tak in 2023, he continued building his independent "
            "digital presence through news updates, interviews and social media content. His journey "
            "highlights an important shift in the media industry. Traditionally, journalists built "
            "their reach through established television networks and media organisations. Today, "
            "individual creators can build their own audiences, distribution channels and personal "
            "brands. The bigger lesson for professionals is that your skills, credibility and "
            "relationship with your audience can become valuable assets beyond your employer. "
            "A job gives you a platform. Your personal brand can give you an identity of your own.")
    result = analyse(RecommendRequest(text=text))
    assert result.detected_scenario == "professional_insight_and_industry_trend"
    intents = {h.expression_intent for h in result.audience_response_hypotheses}
    assert intents == {"appreciate", "acknowledge", "contribute_to_discussion"}
    assert result.author_context["annotations"] == []
    assert result.author_context["interpretation_type"] == "not_determined"
    assert result.user_control["automatic_action_permitted"] is False


def test_professional_keyword_alone_does_not_force_professional_insight_scenario():
    result = analyse(RecommendRequest(text="I work as a journalist."))
    assert result.recommendation_status == "abstained"


def test_professional_scenario_can_be_selected_manually():
    result = analyse(RecommendRequest(text="A career post", scenario_hint="professional_insight_and_industry_trend"))
    assert result.detected_scenario == "professional_insight_and_industry_trend"
    assert result.recommendation_status == "suggestions_available"
