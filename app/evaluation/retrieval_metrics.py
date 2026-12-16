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

def calculate_recall(hit_count, expected_count):
    if expected_count == 0:
        return None

    return hit_count / expected_count


def calculate_precision(hit_count, retrieved_count):
    if retrieved_count == 0:
        return None

    return hit_count / retrieved_count