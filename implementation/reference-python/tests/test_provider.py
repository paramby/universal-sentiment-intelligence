from usi.models import RecommendRequest
from usi.providers import build_response

def test_ai_response_is_normalised_and_user_control_preserved():
    req=RecommendRequest(text='I got promoted today!')
    result=build_response(req, {
      'detected_scenario':'achievement',
      'author_context':{'annotations':[{'concept':'positive_achievement_context','confidence':0.8}], 'communicative_intents':['sharing_achievement']},
      'audience_response_hypotheses':[{'expression_intent':'congratulate','confidence':0.7,'rationale_code':'ACHIEVEMENT','caveat':'A warm message may fit.'}],
      'recommendation_status':'suggestions_available'
    }, 'test-model')
    assert result.recommendation_status == 'suggestions_available'
    assert result.audience_response_hypotheses[0].expression_intent == 'congratulate'
    assert result.user_control['automatic_action_permitted'] is False

def test_unknown_intents_are_removed_and_can_cause_abstention():
    req=RecommendRequest(text='ambiguous post')
    result=build_response(req, {
      'detected_scenario':'other',
      'audience_response_hypotheses':[{'expression_intent':'infer_personality','confidence':0.99}],
      'recommendation_status':'suggestions_available'
    }, 'test-model')
    assert result.recommendation_status == 'abstained'
    assert result.audience_response_hypotheses == []
    assert result.detected_scenario is None

def test_confidence_is_clamped():
    req=RecommendRequest(text='post')
    result=build_response(req, {
      'detected_scenario':'achievement',
      'audience_response_hypotheses':[{'expression_intent':'celebrate','confidence':4.2}],
      'recommendation_status':'suggestions_available'
    }, 'test-model')
    assert result.audience_response_hypotheses[0].confidence == 1.0
