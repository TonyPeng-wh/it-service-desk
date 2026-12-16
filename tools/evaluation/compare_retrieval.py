from app.knowledge_base.manual_store import load_employee_passages
from app.knowledge_base.retrieval import retrieve
from tools.evaluation.read_eval import load_dev_cases
from app.evaluation.retrieval_metrics import (
    build_evidence_keys,
    calculate_recall,
    calculate_precision,
)


def main():
    # 加载知识库
    passages = load_employee_passages()

    # 加载开发评测题集
    cases = load_dev_cases()

    # 遍历评测题集
    for case in cases:

        # 获取题目编号
        case_id = case["case_id"]

        # 获取用户角色
        user_role = case.get("user_role", "employee")

        # 暂时跳过非普通员工的题目
        if user_role != "employee":
            print(f"\n{case_id}：跳过，用户权限不匹配")
            continue

        # 暂时跳过没有标准证据的题目
        if not case["expected_evidence"]:
            print(f"\n{case_id}：跳过，没有标准证据")
            continue

        # 提取测试问题和标准证据
        question = case["question"]
        expected_evidence = case["expected_evidence"]

        # 执行检索
        selected = retrieve(question, passages)

        # 将标准证据转换为集合
        expected_keys = build_evidence_keys(expected_evidence)

        # 将实际检索结果转换为集合
        retrieved_keys = build_evidence_keys(selected)

        # 计算两个集合的交集
        matched_keys = expected_keys & retrieved_keys

        # 计算正确命中数量
        hit_count = len(matched_keys)

                # 统计标准证据数量
        expected_count = len(expected_keys)

        # 统计实际检索数量
        retrieved_count = len(retrieved_keys)

        # 计算召回率
        recall = calculate_recall(hit_count, expected_count)

        # 计算精确率
        precision = calculate_precision(hit_count, retrieved_count)

        # 打印评测结果
        print("\n========== 检索评测结果 ==========")
        print("题目编号：", case_id)
        print("测试问题：", question)
        print("标准证据数量：", expected_count)
        print("实际检索数量：", retrieved_count)
        print("正确命中数量：", hit_count)

        if recall is None:
            print("召回率：不适用")
        else:
            print(f"召回率：{recall:.2%}")

        if precision is None:
            print("精确率：不适用")
        else:
            print(f"精确率：{precision:.2%}")

if __name__ == "__main__":
    main()