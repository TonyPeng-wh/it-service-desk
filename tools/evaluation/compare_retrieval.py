from app.knowledge_base.manual_store import load_employee_passages
from app.knowledge_base.retrieval import retrieve
from tools.evaluation.read_eval import load_dev_cases


def main():
    # 加载知识库
    passages = load_employee_passages()

    # 加载开发评测题集
    cases = load_dev_cases()

    # 遍历评测题集
    for case in cases:

        # 暂时只测试 Q003
        if case["case_id"] != "Q003":
            continue

        # 提取测试问题和标准证据
        question = case["question"]
        expected_evidence = case["expected_evidence"]

        # 执行检索
        selected = retrieve(question, passages)

        # 打印测试问题
        print("题目编号：", case["case_id"])
        print("测试问题：", question)

        # 打印标准证据
        print("\n========== 标准证据 ==========")
        print("标准证据数量：", len(expected_evidence))

        for evidence in expected_evidence:
            print(evidence["text"])

        # 打印实际检索结果
        print("\n========== 实际检索结果 ==========")
        print("检索数量：", len(selected))

        for match in selected:
            print(match["text"])


if __name__ == "__main__":
    main()