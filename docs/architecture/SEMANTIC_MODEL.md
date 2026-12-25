# USI Semantic Model — short guide

Keep these concepts distinct:

1. **Content context** — what the submitted content communicates in context.
2. **Author context** — author-provided or content-inferred annotations about the message's expressed tone, affect or communicative purpose; not private mental state.
3. **Audience-response hypothesis** — a possible context-appropriate response; not a claim about any identified reader's actual feelings.
4. **Expression intent** — the communicative purpose a person may choose, such as offering condolence or sending goodwill.
5. **Platform action** — a platform-specific control or activity. It is not the same thing as an expression intent.
6. **Recommendation** — a suggestion requiring human choice; not an action already completed.
7. **Abstention** — the system withholds unsupported analysis or recommendations.
8. **No response** — a valid user choice, distinct from system abstention.

Core safety invariants:
- `userActionRequired` is true for recommendations.
- `automaticActionPermitted` is false in the Core profile.
- `userChoiceRequired` is true.
- Audience-response hypotheses use `possible-response-not-individual-feeling`.
