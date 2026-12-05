import json
from pathlib import Path

project_dir = Path(__file__).resolve().parents[1]
cases_path = project_dir / "evaluation" / "dev_cases.json"

with cases_path.open("r", encoding="utf-8") as cases_file:
    cases = json.load(cases_file)

for case in cases:
    print(case["case_id"])
    evidence_list = case["expected_evidence"]

    if evidence_list:
        for evidence in evidence_list:
            print(evidence["text"])
    else:
        print("这道题没有标注证据。")