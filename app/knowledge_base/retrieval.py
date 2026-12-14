def retrieve(question, passages, top_k=2):
    # 第一次查找：用员工输入的完整原样连续文字去搜
    matches = []
    for passage in passages:
        if question in passage["text"]:
            matches.append(passage)

    # 第二次查找：整句没有命中，就从问题里挑出业务词
    if not matches:
        vocabulary = ["锁定", "身份验证", "忘记密码", "旧密码", "权限申请", "工单" ,"准备"]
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

    return matches[:top_k]
