# USI Project Status

**As of 26 December 2026 — initial repository package**

## Available
- Core Exchange Specification 0.1 (DOCX and Markdown working draft)
- JSON Schema Draft 2020-12
- Provisional expression-intent vocabulary
- Three example payloads
- Eight initial conformance vectors
- Experimental Python/FastAPI prototype and Phase 7 tests
- Synthetic evaluation data and diagnostic report (now includes public-issue discussion and professional insight)
- Governance Charter 0.1 and contribution policy drafts

## Recent repository update — 26 December 2026
- Added provisional `public_issue_discussion` scenario and `contribute_to_discussion` intent.
- Added UPI transaction-charge discussion regression case, UI sample and conformance vector CV-007.
- Rule detection requires both issue-domain and discussion-invitation signals to reduce topic-only false positives.

## Not yet complete
- Independent technical and cultural review
- Multilingual vocabulary validation
- Privacy threat model and data-retention profile
- Formal contributor/IP mechanism and final licensing confirmation
- Independent implementations and cross-implementation tests
- Stable 1.0 semantics or certification process
- W3C Community Group proposal or ISO/IEC work item

## Important limitations
The reference prototype is not a production safety system. Synthetic evaluation results are not representative performance evidence. No claim is made about novelty, patentability, freedom to operate or standards-body endorsement.

## Recent repository update — 26 December 2026 (0.1.2)
- Added provisional `professional_insight_and_industry_trend` scenario.
- Added a regression example based on the LinkedIn post about a journalist/creator building an independent audience and the broader personal-branding lesson.
- Rule detection requires both a professional/person signal and an industry-or-career insight signal.
- Suggestions are `appreciate`, `acknowledge` and `contribute_to_discussion`; no emotion, admiration or agreement is inferred.
- Added evaluation case PR001, conformance vector CV-008, and a browser-demo sample.
