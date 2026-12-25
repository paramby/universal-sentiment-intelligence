# USI — Universal Sentiment Intelligence

**An independent, open, model-neutral and platform-neutral working-draft initiative.**

USI explores an interoperable way for applications to interpret the communicative context of social content and recommend appropriate human expression intents—without assuming that every post should receive a generic Like.

> **Status:** USI Core Exchange Specification 0.1 is an early working draft. USI is not currently a W3C, ISO, IEC, IEEE or other standards-body standard or endorsement. The vocabulary and semantics are provisional and require independent review.

## Why USI?

A generic reaction control can be ambiguous or inappropriate across different contexts. A post about bereavement, a personal achievement, a request for help, a festive greeting an open public-issue discussion, or a post drawing lessons from a professional journey and industry trend may call for different ways of responding. USI aims to provide a common semantic layer so applications can present context-appropriate choices.

## What USI standardises (proposed)

- A structured exchange object for content context and analysis.
- Separation of author-expressed context from possible audience-response hypotheses.
- A versioned vocabulary of human expression intents, including `contribute_to_discussion` for open discussions without presumed agreement.
- Optional platform-specific action mappings kept separate from semantic intent.
- Uncertainty, rationale, provenance and abstention.
- A strong user-control rule: the user chooses; automatic reactions or posting are not permitted by the Core 0.1 profile.

## Current reference-prototype scenarios

The experimental Python rules currently cover:

- Bereavement / loss
- Achievement / good news
- Difficult health news
- Request for help
- Greeting and goodwill
- Public-issue discussion (for example, an open discussion about UPI transaction charges)
- Professional insight and industry trend (for example, a journalist or creator journey used to discuss personal branding and changing media careers)

For public-issue discussion, the rule baseline looks for both issue-domain context and a discussion invitation. It may suggest `contribute_to_discussion` or `acknowledge`; it does not assume that the reader agrees with the author. For professional insight posts, the baseline looks for both a professional/person signal and a wider industry-or-career insight signal. It may suggest appreciation, acknowledgement or a relevant perspective; it does not assume admiration, agreement or the feelings of the author or subject. These are narrow demonstration rules, not general-purpose semantic understanding.

## What USI does not do

- It does not diagnose or assert an individual's internal emotional state.
- It does not require emotion profiling or sensitive-trait inference.
- It does not optimise engagement, outrage, addiction or emotional vulnerability.
- It does not automatically post, react, comment or message.
- It does not claim universal cultural correctness.

## Repository map

| Path | Purpose |
|---|---|
| `spec/` | Human-readable Core 0.1 specification |
| `schema/` | JSON Schema for the core exchange object |
| `vocabulary/` | Provisional expression-intent vocabulary |
| `examples/` | Example exchange payloads |
| `conformance/` | Initial conformance vectors |
| `implementation/reference-python/` | Experimental Python/FastAPI reference prototype and tests |
| `docs/governance/` | Governance charter |
| `GOVERNANCE.md` | Decision-making and change control |
| `CONTRIBUTING.md` | Contribution workflow |
| `CODE_OF_CONDUCT.md` | Community conduct draft |
| `LICENSES.md` | Proposed asset-by-asset licensing approach |
| `proposals/` | Change proposal template |

## Quick start — reference Python prototype

The prototype is illustrative and experimental; it is not a complete normative implementation.

```bash
cd implementation/reference-python
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -q
uvicorn usi.api:app --reload
```

Open `http://127.0.0.1:8000/docs` for the API documentation if the API starts successfully.

## Validate an example against the JSON Schema

Install `jsonschema` and run:

```bash
python -m pip install jsonschema
python - <<'PY'
import json
from jsonschema import Draft202012Validator

schema = json.load(open("schema/usi-core-exchange.schema.json", encoding="utf-8"))
validator = Draft202012Validator(schema)
for path in ["examples/abstention.json", "examples/happy-christmas-learning.json", "examples/upi-public-discussion.json"]:
    payload = json.load(open(path, encoding="utf-8"))
    errors = list(validator.iter_errors(payload))
    print(path, "PASS" if not errors else "FAIL")
    for error in errors:
        print(" -", error.message)
PY
```

Schema validation checks structure, not semantic safety, cultural appropriateness or interoperability. See `conformance/`.

## Current maturity

- Core exchange schema and examples: working draft.
- Expression-intent vocabulary: provisional.
- Reference Python engine: experimental; rule-based baseline and provider abstraction.
- Evaluation set: synthetic and small; not representative of global populations.
- Conformance suite: initial test vectors only; not a certification programme.

The current synthetic evaluation set includes a public-issue discussion case; its labels remain provisional. The Phase 7 synthetic evaluation results are development diagnostics, not evidence of real-world accuracy or generalisation. Do not present them as validated performance claims.

## Contributing

Start with `CONTRIBUTING.md`. Please focus especially on:
- semantics and vocabulary review;
- multilingual and cultural review;
- privacy, safety and accessibility;
- independent implementations;
- conformance vectors and reproducible evaluation.

Do not submit private social-media posts, personal data or confidential information.

## Governance and licensing

See `GOVERNANCE.md`, `docs/governance/USI_Governance_Charter_v0.1.docx` and `LICENSES.md`. Licensing is proposed and should be confirmed after legal review before broad external contributions or formal standards-body participation.

## Citation

If referencing this project, describe it as **“USI Core Exchange Specification 0.1 (working draft)”** and include the repository version or commit. Do not describe USI as an internationally recognised or W3C/ISO standard.

## Contact and project status

Project discussions should happen through public issues and proposals once the repository is published. This package is prepared for initial repository creation; no public GitHub repository has been created by this archive alone.
