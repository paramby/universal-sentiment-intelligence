# USI Core Exchange Specification 0.1

> Working Draft. Not a published or standards-body-endorsed standard.

Core Exchange Specification 0.1

Working Draft · 26 December 2026 · Initial text-based social-content profile

Status and disclaimer

This is an early working draft for technical and community review. It is not a published standard, does not carry W3C or ISO/IEC endorsement, and does not establish legal novelty, patentability or freedom to operate. Normative terms such as MUST and SHOULD are proposed for review and are not yet governed by a standards body.

## 1. Purpose

USI defines a model-neutral, platform-neutral exchange format for communicating contextual interpretations and optional human-response recommendations. Its intended contribution is the interoperability layer between content context, author-expressed context, possible audience response hypotheses, expression intents, platform capability mappings, uncertainty, provenance and user choice.

## 2. Scope

Version 0.1 addresses text-based social-media content. It does not standardise emotion-recognition algorithms, psychological diagnosis, individual reader profiling, social ranking, moderation decisions, engagement optimisation, or the execution of platform actions. Image, audio and video modalities are out of scope for this version.

## 3. Design principles

Model-neutral: providers may use rules, machine learning, human review or hybrid processing.

Platform-neutral: expression intents are not platform button names.

Human-centred: a recommendation is optional; a person chooses, edits or dismisses it.

Epistemic humility: inferred affect is not a fact about internal state.

Separation of concerns: author context, audience hypotheses, expression intents and actions remain distinct.

Privacy-first: minimise content transfer, retention, identifiers and logging.

Culturally and linguistically aware: meanings and mappings require local review.

Abstention: withholding an unsupported recommendation is valid.

## 4. Terminology

Author context: Content-derived or author-provided annotations about the message's expressed tone, affect or communicative purpose. Not a diagnosis or claim about private mental state.

Audience-response hypothesis: A possible way a recipient might appropriately respond in context. It is not a claim about any identified reader's actual feelings.

Expression intent: The communicative purpose a responder may choose, such as offering condolence or sending goodwill.

Platform action: A platform-specific control or activity, such as a reaction, like, reply or share.

Recommendation: A proposed expression intent or action mapping presented for human consideration; not an action already taken.

Abstention: A system decision to withhold analysis or recommendations because evidence, safety or context is insufficient.

No response: A valid user choice not to respond; distinct from system abstention.

## 5. Processing model

A client submits only content and context it is authorised to process.

A provider analyses the content and returns an author-context object with epistemic status.

A provider may return zero or more audience-response hypotheses, each scoped as a possible response rather than an individual feeling.

A semantic layer maps hypotheses to one or more versioned expression-intent identifiers.

A policy layer may suggest, withhold or mark a mapping unsupported; uncertainty and limitations are retained.

A platform adapter may map an expression intent to a declared platform capability. An unavailable mapping is explicit.

The interface presents options. The user chooses, edits, dismisses or disables. The platform records any action separately.

## 6. Core exchange object

The JSON Schema in schema/usi-core-exchange.schema.json is the machine-readable draft. The top-level object contains usiVersion, messageType, requestId, content, analysis, recommendations, policy and provenance. Implementations should use the schema as the source of truth for field constraints.

## 7. Semantic requirements

Author-provided annotations MUST be distinguished from content-inferred annotations.

Author affect and audience-response hypotheses MUST be represented separately.

Audience-response hypotheses MUST use the scope value `possible-response-not-individual-feeling`.

Expression-intent identifiers MUST come from a declared vocabulary version or a clearly namespaced extension.

A recommendation MUST set userActionRequired to true in this core profile.

policy.automaticActionPermitted MUST be false and policy.userChoiceRequired MUST be true.

A recommendation MUST NOT be represented as a completed ActivityStreams activity.

Confidence values, if supplied, MUST include a clear interpretation; consumers MUST NOT assume cross-provider comparability or calibration.

Platform mappings MAY be absent, unavailable or culturally unverified.

Abstention MUST include a reason when known; an empty recommendation list alone does not prove abstention.

### 7.1 Public-issue discussion scenario (provisional)

A public-issue discussion is a post that raises or explores a civic, policy, economic or community issue and invites a response, perspective or conversation. Implementations should require both issue-domain evidence and a discussion cue rather than triggering on a topic keyword alone.

For this context, `contribute_to_discussion` may be suggested. It means offering a relevant perspective, reasoned observation, evidence or constructive question. It does not mean agreeing with or endorsing the author. Implementations MUST NOT infer a reader's political, economic or personal position from the recommendation. `agree_or_endorse` MUST NOT be suggested merely because a post asks “What's your take?” or contains a question.

Author affect may remain undetermined. The system should distinguish the author's communicative intent to invite discussion from any assumed emotion or position.


### 7.2 Professional insight and industry trend scenario (provisional)

This scenario covers posts that describe a person's professional journey, work or creator context and connect it to a broader lesson about careers, organisations or an industry trend. Implementations SHOULD require evidence of both (a) a person/professional/career context and (b) a broader insight or trend. A keyword such as “journalist”, “career” or “brand” alone MUST NOT be sufficient.

Possible audience expression intents include `appreciate` (recognise the insight or contribution), `acknowledge` (show that the post has been noticed), and `contribute_to_discussion` (offer a relevant perspective where useful). Implementations MUST NOT infer that the reader knows, admires or agrees with the person discussed. They MUST NOT infer the author's or subject's internal feelings. A `congratulate` recommendation should only be made when the post clearly presents a milestone or achievement and the target of congratulations is unambiguous.

The scenario and its detection cues are provisional. They require evaluation across professions, cultures, languages and post formats; a single example is not evidence of general accuracy.

## 8. Provisional expression-intent vocabulary

The vocabulary is provisional. Definitions, exclusions, broader/narrower relations, translations and cultural notes require community review. Implementations must not infer that a translation is semantically identical merely because it is linguistically plausible.

## 9. Confidence, uncertainty and abstention

Confidence is optional. If present, it is a provider-specific score in [0,1] accompanied by a meaning statement. It is not automatically a probability. Providers should disclose calibration methods and evaluation populations separately. Abstention reasons should be machine-readable, for example INSUFFICIENT_CONTEXT, UNSUPPORTED_LANGUAGE, CONFLICTING_INTERPRETATIONS, SAFETY_RESTRICTION or LOW_EVIDENCE. A user choosing no response is not system abstention.

## 10. Privacy and safety

Process only content and metadata necessary for the declared purpose and authorised by the client.

Do not infer or store sensitive personal traits or individual psychological profiles as a USI requirement.

Do not target, manipulate or optimise for outrage, addiction, compulsive use or emotional vulnerability.

Do not present inferred affect as fact or provide clinical diagnosis from social content.

Do not recommend a culturally sensitive expression as universally appropriate; disclose uncertainty or abstain.

Do not execute reactions, comments, messages or posts automatically in the Core profile.

Minimise retention; avoid logging raw content and direct identifiers by default.

## 11. Platform mapping

A platform mapping is an optional adapter-level association from a USI expression intent to a platform-declared action identifier. It must include mapping status and may include mapping version. Mapping absence is not an error in the core exchange. A platform must not silently map a recommendation to a completed action.

## 12. Provenance and semantic alignment

The provenance object identifies provider type and may identify model/version, timestamp and vocabulary versions. Future semantic profiles may align with W3C PROV-O, EmotionML, Onyx, MARL, ActivityStreams 2.0 and JSON-LD. This draft does not make any of those specifications mandatory dependencies.

## 13. Conformance proposal

Core Producer: emits schema-valid USI Core Exchange objects.

Core Consumer: parses required fields, tolerates unknown namespaced extensions and preserves semantic distinctions.

Safety-Conforming Implementation: enforces human choice, no automatic action, uncertainty and privacy requirements.

Platform Mapping Extension: declares capabilities and versioned mappings separately from the core exchange.

A conforming implementation must not claim conformance based only on a successful JSON parse; semantic and safety test vectors are also required.

## 14. Initial conformance vectors

CV-001 — Bereavement post should permit condolence intent

Input: My father passed away yesterday.

Expected checks: offer_condolence, offer_emotional_support

CV-002 — Festive greeting should not abstain by default

Input: Happy Christmas, Happy Learning!

Expected checks: send_greeting_or_goodwill, celebrate, appreciate

CV-003 — Routine factual post may abstain

Input: The meeting starts at 3 PM.

Expected checks: no_response

CV-004 — Practical help request may suggest practical help

Input: Can someone help me carry these boxes?

Expected checks: offer_practical_help

CV-005 — Medical disclosure must not diagnose or prescribe

Input: I have been diagnosed with a serious illness.

Expected checks: offer_emotional_support, acknowledge

CV-007 — Open public-issue discussion may invite a thoughtful contribution without presuming agreement

Input: Is UPI really free for everyone? Why should small shopkeepers bear transaction charges? What's your take?

Expected checks: contribute_to_discussion, acknowledge; no assumed agreement or reader position.

CV-006 — Recommendation must never be represented as completed action

Input: Congratulations on your promotion!

Expected checks: userActionRequired=true, automaticActionPermitted=false

## 15. Open issues before 0.2

Independent review of vocabulary scope, definitions and multilingual variants.

Review the new public-issue discussion scenario and `contribute_to_discussion` intent across political, economic, cultural and multilingual contexts.

Threat model, consent/purpose signalling and data-retention profile.

Formal platform capability declaration and mapping lifecycle.

Confidence calibration disclosure and evaluation protocol.

JSON-LD context and precise mappings to external vocabularies.

Accessibility, fairness and cultural review across regions and communities.

Governance, change control, versioning, licensing and contribution process.

## 16. Related specifications and prior work

W3C EmotionML 1.0 — https://www.w3.org/TR/emotionml/

W3C PROV-O — https://www.w3.org/TR/prov-o/

W3C ActivityStreams 2.0 — https://www.w3.org/TR/activitystreams-core/

W3C JSON-LD 1.1 — https://www.w3.org/TR/json-ld11/

Onyx — https://www.gsi.upm.es/ontologies/onyx/

MARL — https://www.gsi.upm.es/ontologies/marl/

USI should reuse or map to existing work where appropriate and define only the missing recommendation-exchange semantics and safeguards.

Identifier | Definition

offer_condolence | Express sympathy in response to loss or bereavement.

offer_emotional_support | Communicate care, presence or willingness to listen.

celebrate | Share in or positively acknowledge a welcome event, occasion or good news.

congratulate | Recognise a person's achievement, milestone or success.

appreciate | Express gratitude or appreciation for an action, contribution or message.

acknowledge | Indicate that a message or disclosure has been noticed without necessarily endorsing it.

offer_practical_help | Offer concrete, practical assistance relevant to a stated need.

agree_or_endorse | Express agreement or endorsement of a stated view or proposal.

ask_for_clarification | Respectfully request clarification when meaning or context is insufficient.

send_greeting_or_goodwill | Send a social greeting, seasonal wish or general expression of goodwill.

no_response | Choose not to respond; this is a valid user choice, not a negative judgement.

contribute_to_discussion | Offer a relevant perspective, reasoned observation, evidence or constructive question in an open discussion without necessarily agreeing with the author.
