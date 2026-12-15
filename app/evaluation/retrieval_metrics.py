def build_evidence_keys(records):
    keys = set()

    for item in records:
        key = (
            item["file_name"],
            item["version"],
            item["text"]
        )

        keys.add(key)

    return keys