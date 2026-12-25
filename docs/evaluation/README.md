# Evaluation notes

The bundled Phase 7 dataset is synthetic and small. Its metrics are useful for regression testing the prototype only. They do not establish real-world accuracy, cultural validity, clinical safety, or generalisation to other languages/platforms/populations.

Future evaluation should include:
- independently authored and licensed datasets;
- language and cultural stratification;
- human review and inter-rater agreement;
- calibration analysis for any confidence scores;
- abstention quality and harm-oriented metrics;
- false-positive and false-negative analysis by scenario;
- privacy-preserving test methods;
- independent replication.


## Public-issue discussion case

Dataset v0.3.0 includes a UPI transaction-charges example labelled `public_issue_discussion`, with `contribute_to_discussion` and `acknowledge` as provisional expected intents. The rule baseline requires both an issue-domain signal and an invitation-to-discuss signal. It deliberately does not infer agreement, disagreement, political affiliation or the reader's economic position. This one synthetic example does not establish general performance on public-policy or economic discussions.


Dataset v0.4.0 adds PR001, a synthetic LinkedIn-style post describing a journalist/creator's independent audience and drawing a broader lesson about personal branding and industry change. The baseline requires both professional/person context and a broader industry/career insight cue. Expected intents are appreciation, acknowledgement and (optionally) a relevant contribution. It must not infer admiration, agreement or anyone's internal feelings. This single example is not evidence of general performance on professional-content posts.
