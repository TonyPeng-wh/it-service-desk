import json
from pathlib import Path


def load_dev_cases():
    evaluation_dir = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "evaluation"
    )

    cases_path = evaluation_dir / "dev_cases.json"

    with cases_path.open("r", encoding="utf-8") as cases_file:
        cases = json.load(cases_file)

    return cases


def main():
    cases = load_dev_cases()

    for case in cases:
        print(case["case_id"])

        evidence_list = case["expected_evidence"]

        if evidence_list:
            for evidence in evidence_list:
                print(evidence["text"])
        else:
            print("这道题没有标注证据。")


if __name__ == "__main__":
    main()