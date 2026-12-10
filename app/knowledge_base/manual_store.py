import json
from pathlib import Path


def load_employee_passages():
    data_dir = Path(__file__).resolve().parents[2] / "data"
    manifest_path = data_dir / "manifest" / "document_manifest.json"

    with manifest_path.open("r", encoding="utf-8") as manifest_file:
        documents = json.load(manifest_file)

    passages = []

    for document in documents:
        if document["permission"] != "all_employees":
            continue

        file_path = data_dir / "corpus" / document["file_name"]
        with file_path.open("r", encoding="utf-8") as manual_file:
            text = manual_file.read()

        section = ""
        for line in text.splitlines():
            line = line.strip()

            if line.startswith("## "):
                section = line.removeprefix("## ")
            elif section and line:
                passages.append({
                    "file_name": document["file_name"],
                    "version": document["version"],
                    "section": section,
                    "text": line,
                })

    return passages
