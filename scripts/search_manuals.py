import json
from pathlib import Path

project_dir = Path(__file__).resolve().parents[1]
manifest_path = project_dir / "manifest" / "document_manifest.json"

with manifest_path.open("r", encoding="utf-8") as manifest_file:
    documents = json.load(manifest_file)

passages = []

for document in documents:
    if document["permission"] != "all_employees":
        continue

    file_path = project_dir / "corpus" / document["file_name"]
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


#   输入校验，防止输入为空。
question = input("请输入问题或关键词：").strip()
if not question:
    raise SystemExit("请输入问题或关键词。")

# 第一次查找：用员工输入的完整原样连续文字去搜
matches = []
for passage in passages:
    if question in passage["text"]:
        matches.append(passage)

# 第二次查找：整句没有命中，就从问题里挑出业务词
if not matches:
    vocabulary = ["锁定", "身份验证", "忘记密码", "旧密码", "权限申请", "工单"]
    terms = []

    for word in vocabulary:
        if word in question:
            terms.append(word)

    for passage in passages:
        score = 0

        for term in terms:
            if term in passage["text"]:
                score += 1

        if score > 0:
            match = passage.copy()
            match["score"] = score
            matches.append(match)

    matches.sort(key=lambda match: match["score"], reverse=True)


top_k = 2
selected = matches[:top_k]

blocks = []
for number, match in enumerate(selected, start=1):
    source = f"{match['file_name']} {match['version']} · {match['section']}"
    block = f"[{number}] {source}\n{match['text']}"
    blocks.append(block)

context = "\n\n".join(blocks)

if context:
    print("问题：", question)
    print("检索到的原文：")
    print(context)
else:
    print("员工可见手册中没有检索到相关原文。")