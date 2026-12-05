import json
from pathlib import Path

project_dir = Path(__file__).resolve().parents[1]
cases_path = project_dir / "evaluation" / "dev_cases.json"

with cases_path.open("r", encoding="utf-8") as cases_file:
    cases = json.load(cases_file)

case = cases[0]
evidence_list = case["expected_evidence"]
evidence = evidence_list[0]
print(evidence["text"])