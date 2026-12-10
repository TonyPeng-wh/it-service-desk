import json
from pathlib import Path


data_dir = Path(__file__).resolve().parents[2] / "data"
manifest_path = data_dir / "manifest" / "document_manifest.json"

with manifest_path.open("r", encoding="utf-8") as manifest_file:
    documents = json.load(manifest_file)

target_id = "IT-LOGIN"
document = None

for record in documents:
    if record["source_id"] == target_id:
        document = record
        break

if document is None:
    raise ValueError(f"清单里找不到手册：{target_id}")

file_name = document["file_name"]
file_path = data_dir / "corpus" / file_name

with file_path.open("r", encoding="utf-8") as manual_file:
    text = manual_file.read()

