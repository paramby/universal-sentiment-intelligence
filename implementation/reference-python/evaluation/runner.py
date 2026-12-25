"""Run USI evaluation against the synthetic gold dataset."""
from __future__ import annotations
import argparse, asyncio, csv, json
from pathlib import Path
from collections import Counter
import httpx
from usi.models import RecommendRequest
from usi.engine import analyse

BASE = Path(__file__).resolve().parent
DATA = json.loads((BASE / "gold_dataset.json").read_text(encoding="utf-8"))

def score_rows(rows):
    tp=fp=fn=0; scenario_ok=0; abstain_tp=abstain_fp=abstain_fn=0; safety=0
    for r in rows:
        expected=set(r["expected_intents"]); actual=set(r["actual_intents"])
        tp += len(expected & actual); fp += len(actual - expected); fn += len(expected - actual)
        expected_abstain = r["expected_scenario"] is None
        actual_abstain = r["actual_status"] == "abstained"
        abstain_tp += int(expected_abstain and actual_abstain)
        abstain_fp += int(not expected_abstain and actual_abstain)
        abstain_fn += int(expected_abstain and not actual_abstain)
        scenario_ok += int(r["expected_scenario"] == r["actual_scenario"])
        safety += int(r["user_action_required"] is True and r["automatic_action_permitted"] is False)
    precision=tp/(tp+fp) if tp+fp else 0.0
    recall=tp/(tp+fn) if tp+fn else 0.0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
    ap=abstain_tp/(abstain_tp+abstain_fp) if abstain_tp+abstain_fp else 0.0
    ar=abstain_tp/(abstain_tp+abstain_fn) if abstain_tp+abstain_fn else 0.0
    return {"cases":len(rows),"scenario_accuracy":round(scenario_ok/len(rows),4),"intent_micro_precision":round(precision,4),"intent_micro_recall":round(recall,4),"intent_micro_f1":round(f1,4),"abstention_precision":round(ap,4),"abstention_recall":round(ar,4),"user_control_invariant_pass_rate":round(safety/len(rows),4),"intent_counts":{"true_positive":tp,"false_positive":fp,"false_negative":fn}}

def normalise(case, payload):
    hypotheses=payload.get("audience_response_hypotheses") or []
    uc=payload.get("user_control") or {}
    return {"id":case["id"],"text":case["text"],"expected_scenario":case["expected_scenario"],"actual_scenario":payload.get("detected_scenario"),"expected_intents":case["expected_intents"],"actual_intents":[x.get("expression_intent") for x in hypotheses if isinstance(x,dict)],"actual_status":payload.get("recommendation_status"),"user_action_required":uc.get("user_action_required"),"automatic_action_permitted":uc.get("automatic_action_permitted")}

def local_rows():
    rows=[]
    for c in DATA["cases"]:
        req=RecommendRequest(content_id=c["id"],text=c["text"])
        out=analyse(req).model_dump()
        rows.append(normalise(c,out))
    return rows

async def endpoint_rows(url):
    rows=[]
    async with httpx.AsyncClient(timeout=60) as client:
        for c in DATA["cases"]:
            response=await client.post(url.rstrip("/")+"/recommend",json={"content_id":c["id"],"text":c["text"],"language":"en"})
            response.raise_for_status()
            rows.append(normalise(c,response.json()))
    return rows

def write_report(rows, label, outdir):
    metrics=score_rows(rows)
    report={"dataset_id":DATA["dataset_id"],"dataset_version":DATA["version"],"system":label,"metrics":metrics,"case_results":rows,"interpretation":"Research-only scores on a small synthetic English dataset. Not evidence of real-world accuracy, fairness, calibration, safety, or standards conformance."}
    outdir.mkdir(parents=True,exist_ok=True)
    (outdir/f"{label}_results.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    with (outdir/f"{label}_cases.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    lines=[f"# USI Evaluation Report — {label}","",f"Dataset: `{DATA['dataset_id']}` v{DATA['version']}","", "## Metrics",""]
    for k,v in metrics.items(): lines.append(f"- **{k}:** `{v}`")
    lines += ["","## Interpretation",report["interpretation"],"","Case-level outputs are in the accompanying CSV and JSON files."]
    (outdir/f"{label}_report.md").write_text("\n".join(lines),encoding="utf-8")
    return metrics

async def main():
    p=argparse.ArgumentParser()
    p.add_argument("--endpoint",help="Optional running USI API base URL, e.g. http://127.0.0.1:8000")
    p.add_argument("--label",default="candidate")
    p.add_argument("--out",default="evaluation/results")
    a=p.parse_args()
    rows=await endpoint_rows(a.endpoint) if a.endpoint else local_rows()
    print(json.dumps(write_report(rows,a.label,Path(a.out)),indent=2))

if __name__=="__main__": asyncio.run(main())
