import json

from .knowledge_base.manual_store import load_employee_passages
from .llm.prompts import build_messages
from .knowledge_base.retrieval import retrieve


def main():
    passages = load_employee_passages()
    question = input("请输入问题或关键词：").strip()
    if not question:
        raise SystemExit("请输入问题或关键词。")

    selected = retrieve(question, passages)
    if selected:
        messages = build_messages(question, selected)
        print(json.dumps(messages, ensure_ascii=False, indent=2))
    else:
        print("员工可见手册中没有检索到相关原文，暂时无法回答。")


if __name__ == "__main__":
    main()
