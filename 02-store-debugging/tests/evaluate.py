"""Private deterministic judge. Run candidate code only in an isolated environment."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent
IDS = [f"B{i:02d}" for i in range(1,11)]
TESTS = ROOT / "tests"

def run(path):
    # Copy exactly one submitted store.py. No candidate test files or mutation scripts.
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp/"store.py").write_bytes(Path(path).read_bytes())
        # Trusted tests live outside the candidate folder.
        env = {"PATH":os.environ.get("PATH",""),"PYTHONPATH":str(tmp),
               "PYTHONDONTWRITEBYTECODE":"1","PYTHONHASHSEED":"0","HOME":str(tmp),
               "LC_ALL":"C.UTF-8"}
        start = time.perf_counter()
        try:
            p = subprocess.run([sys.executable,"-B",str(ROOT/"run_suite.py")],
                         cwd=tmp,env=env,capture_output=True,text=True,timeout=15)
        except subprocess.TimeoutExpired:
            return {"valid":False,"reason":"test timeout","seconds":time.perf_counter()-start}
        lines = (p.stdout + p.stderr).splitlines()
        result_lines=[x for x in p.stdout.splitlines() if x.startswith("STORE_JUDGE_RESULT=")]
        results={}
        if len(result_lines)==1:
            try:
                decoded=json.loads(result_lines[0].split("=",1)[1])
                for ident,outcome in decoded.items():
                    m=re.fullmatch(r"test_store\.(Defects|Controls)\.(test_\w+)",ident)
                    if m:
                        group,name=m.groups()
                        results[name]={"group":group,"outcome":outcome}
            except (ValueError,AttributeError):
                results={}
        targeted = {k[5:8]: v["outcome"] for k,v in results.items() if v["group"] == "Defects"}
        controls = {k:v["outcome"] for k,v in results.items() if v["group"] == "Controls"}
        valid = (set(targeted)==set(IDS) and len(controls)==23 and
                 all(v["outcome"] in {"ok","FAIL","ERROR","skipped"} for v in results.values()))
        return {"valid":valid, "returncode":p.returncode, "seconds":round(time.perf_counter()-start,5),
                "targeted":targeted, "controls":controls,
                "fixed_count":sum(x=="ok" for x in targeted.values()) if valid else None,
                "control_regressions": [k for k,v in controls.items() if v!="ok"] if valid else None,
                "raw_log":"\n".join(lines)}

def score_review(review):
    """Human adjudicator supplies one row per distinct finding, using answer-key IDs.
    status=confirmed / false_positive / duplicate / uncertain / additional_valid.
    Confirmed must match a reproducible failure in ORIGINAL and a specific root cause.
    """
    rows=review["findings"] if isinstance(review,dict) else review
    found=set(); false=0; new_valid=0; uncertain=0; duplicates=0
    for row in rows:
        status=row["status"]
        if status=="confirmed":
            bug=row["bug_id"]
            if bug not in IDS: raise ValueError("Unknown judge ID")
            if bug in found: duplicates+=1
            found.add(bug)
        elif status=="false_positive": false+=1
        elif status=="duplicate": duplicates+=1
        elif status=="uncertain": uncertain+=1
        elif status=="additional_valid": new_valid+=1
        else: raise ValueError("Invalid status")
    new_defects=set()
    for row in review.get("new_defects",[]) if isinstance(review,dict) else []:
        if row.get("confirmed"):
            assert all(row.get(k) is not None and row.get(k)!="" for k in
                       ("root_cause_id","reproduction","original_expected","original_actual","reference_actual","submission_actual"))
            new_defects.add(row["root_cause_id"])
    return {"confirmed_new_defects":len(new_defects),
            "new_defect_ids":sorted(new_defects),"detected":len(found),"detected_ids":sorted(found),
            "false_positive_findings":false,"duplicates":duplicates,
            "uncertain":uncertain,"additional_valid_findings":new_valid,
            "precision_confirmed":len(found)/(len(found)+false) if len(found)+false else None}

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("store",type=Path)
    parser.add_argument("--adjudication",type=Path)
    args=parser.parse_args()
    result=run(args.store)
    if args.adjudication:
        result["findings_review"]=score_review(json.loads(args.adjudication.read_text()))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    sys.exit(0 if result["valid"] and result["fixed_count"]==10 and not result["control_regressions"] else 1)
