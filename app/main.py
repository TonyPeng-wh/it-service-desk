import json

from .knowledge_base.manual_store import load_employee_passages
from .llm.prompts import build_messages
from .knowledge_base.retrieval import retrieve
from .llm.model_client import generate_answer

def main():
    passages = load_employee_passages()
    question = input("请输入问题或关键词：").strip()
    if not question:
        raise SystemExit("请输入问题或关键词。")

    selected = retrieve(question, passages)
    if selected:
        messages = build_messages(question, selected)
        answer = generate_answer(messages)
        print("模型回答：", answer)
    else:
        print("员工可见手册中没有检索到相关原文，暂时无法回答。")


if __name__ == "__main__":
    main()
