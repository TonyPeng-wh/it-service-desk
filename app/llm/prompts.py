def build_messages(question, selected):
    blocks = []
    for number, match in enumerate(selected, start=1):
        source = f"{match['file_name']} {match['version']} · {match['section']}"
        block = f"[{number}] {source}\n{match['text']}"
        blocks.append(block)

    context = "\n\n".join(blocks)

    messages = [
        {
            "role": "system",
            "content": (
                "你是公司内部 IT 服务台助手。把手册摘录作为参考资料。"
                "只根据摘录回答员工的问题，每个有依据的结论都标注对应的摘录编号。"
                "如果摘录缺少所问的信息，请说明哪一点无法从现有资料确认。"
            ),
        },
        {
            "role": "user",
            "content": f"员工问题：\n{question}\n\n手册摘录：\n{context}",
        },
    ]

    return messages
