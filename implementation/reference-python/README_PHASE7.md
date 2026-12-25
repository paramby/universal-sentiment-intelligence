# USI Phase 7 — Evaluation & Validation Framework (0.4.1)

Phase 6 upgrades the Phase 5 web demo with a provider abstraction. The same `/recommend` contract can use the original rule engine or a Chat Completions-compatible LLM endpoint. The provider is selected through environment configuration; no vendor SDK is embedded in the USI semantic layer.

## What changed
- `AnalysisProvider` protocol separates USI exchange semantics from model vendor/runtime.
- `RuleBasedProvider` preserves the no-key local demo.
- `OpenAICompatibleProvider` calls a configurable `/chat/completions` endpoint.
- Structured JSON is validated and normalised against allowed USI scenarios and expression intents.
- Conservative abstention if the model returns no usable recommendation.
- Explicit provider failure (HTTP 502); no silent fallback that could misrepresent a rule result as AI output.
- No automatic social action, user profiling, or persistent storage.

## Run in existing rule mode
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn usi.api:app --reload
```
Open http://127.0.0.1:8000 and http://127.0.0.1:8000/docs.

## Enable an AI provider
Copy `.env.example` to `.env`, then set:

```env
USI_ANALYSIS_PROVIDER=openai_compatible
USI_LLM_BASE_URL=https://api.openai.com/v1
USI_LLM_API_KEY=YOUR_SECRET_KEY
USI_LLM_MODEL=gpt-4o-mini
```

Load environment variables before starting the server. One easy option is to add `from dotenv import load_dotenv; load_dotenv()` at the top of `usi/api.py` (before importing `get_provider`), or export the variables in your shell. Never commit `.env`, expose the key in browser JavaScript, or share it in screenshots. The endpoint must implement the OpenAI Chat Completions API and JSON-object response format. Other vendors and local gateways may work if compatible; compatibility must be tested per provider.

## API contract
`POST /recommend` remains the same request shape as Phase 5:

```json
{"content_id":"demo-001","text":"I got promoted today!","language":"en"}
```

The response retains `author_context`, `audience_response_hypotheses`, `platform_mappings`, `recommendation_status`, and `user_control`.

## Important limitations
This is an engineering prototype, not a validated emotion-recognition system or published standard. LLM outputs can be wrong, culturally insensitive, biased, or overconfident. Scores are uncalibrated estimates, not probabilities. No evaluation dataset, calibration study, multilingual validation, privacy/security assessment, or production threat model is included. Use synthetic/public-safe sample text only. Do not use for clinical decisions, employment, insurance, moderation decisions, individual emotional profiling, or engagement optimisation.

## Architecture

```text
Phase 5 Browser UI
       | POST /recommend
       v
FastAPI USI Exchange API (stable contract)
       |
       v
AnalysisProvider interface
       |--------------------------|
       v                          v
RuleBasedProvider        OpenAICompatibleProvider
                                  |
                                  v
                         Configured model endpoint
       |--------------------------|
       v
USI response normalisation + allow-list validation
       |
       v
User-facing hypotheses, caveats, abstention and choice
```

## Next validation work
1. Define a gold-labelled evaluation set with diverse cultures/languages and adversarial/ambiguous examples.
2. Measure intent precision/recall, abstention quality, calibration and subgroup performance.
3. Compare at least two independent providers and a non-LLM baseline.
4. Add privacy controls, prompt-injection tests, rate limits, audit/provenance design and data-retention policy.
5. Review vocabulary and mappings with users, accessibility experts and standards communities.


## Phase 7 — Evaluation & Validation Framework

A small synthetic, English-only evaluation set and repeatable runner are included under `evaluation/`. Run the rule baseline with `python -m evaluation.runner --label rules_baseline`. To evaluate a running API/provider, use `python -m evaluation.runner --endpoint http://127.0.0.1:8000 --label provider_name`. Outputs include Markdown, JSON and CSV reports. Metrics cover scenario accuracy, expression-intent micro precision/recall/F1, abstention precision/recall and user-control invariants.

**Research caution:** the 30-case dataset is a starter fixture, not a validated benchmark. Its labels are provisional and cannot establish real-world accuracy, fairness, calibration, safety or standards conformance.


## Phase 7.1 — Greeting & goodwill coverage

The evaluation set and rule baseline now recognise positive social greetings and goodwill, including “Happy Christmas”, “Merry Christmas”, “Happy Learning”, “Happy New Year”, “Happy Birthday”, “Good morning”, and “Best wishes”. The scenario is `positive_greeting_goodwill`; its provisional communicative intent is `sending_greeting_or_goodwill`, with possible expression intents `celebrate`, `appreciate`, and `acknowledge`. This is contextual matching, not emotion detection. The LLM provider prompt and allowed scenario list have also been updated. Three synthetic greeting cases have been added to the evaluation dataset.

The `web/` directory is required by `usi.api` for the browser demo and is included in this repository package.


## Phase 10 repository update — public-issue discussion

The reference engine now includes a provisional `public_issue_discussion` scenario. Rule detection requires at least one issue-domain signal (for example UPI, transaction charges or digital payments) and at least one invitation/discussion signal (for example “What's your take?”). This is a small demonstration heuristic, not general topic understanding. The new `contribute_to_discussion` intent supports a relevant perspective or constructive contribution without implying agreement. The model-provider prompt and allow-lists include the new scenario and intent.

The synthetic evaluation set now contains 34 cases, including a UPI transaction-charges discussion. Its labels and scores are development diagnostics only.
