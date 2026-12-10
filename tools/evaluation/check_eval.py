import json
from pathlib import Path

evaluation_dir = Path(__file__).resolve().parents[2] / "data" / "evaluation"
seen_ids = set()

for split in ("dev", "holdout"):
    cases_path = evaluation_dir / f"{split}_cases.json"

    with cases_path.open("r", encoding="utf-8") as cases_file:
        cases = json.load(cases_file)

    for case in cases:
        case_id = case["case_id"]

        if case_id in seen_ids:
            raise ValueError(f"题号重复：{case_id}")
        seen_ids.add(case_id)

        if case["split"] != split:
            raise ValueError(f"{case_id} 的 split 与所在文件不一致")

        has_evidence = bool(case["expected_evidence"])
        if case["answerable"] != has_evidence:
            raise ValueError(f"{case_id} 的可答性与证据列表不一致")

    print(f"{split}: {len(cases)} 道")