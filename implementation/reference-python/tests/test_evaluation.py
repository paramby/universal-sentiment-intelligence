from evaluation.runner import DATA, local_rows, score_rows

def test_dataset_has_unique_ids_and_expected_fields():
    cases=DATA["cases"]
    assert len({c["id"] for c in cases}) == len(cases)
    assert len(cases) >= 25
    assert all("expected_scenario" in c and "expected_intents" in c for c in cases)

def test_local_evaluation_produces_complete_results():
    rows=local_rows()
    assert len(rows) == len(DATA["cases"])
    assert all("actual_status" in r for r in rows)

def test_metrics_are_bounded():
    rows=local_rows(); metrics=score_rows(rows)
    for key in ("scenario_accuracy","intent_micro_precision","intent_micro_recall","intent_micro_f1","abstention_precision","abstention_recall","user_control_invariant_pass_rate"):
        assert 0 <= metrics[key] <= 1
