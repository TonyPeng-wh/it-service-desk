# 内部 IT 服务台 RAG 练习

一个用 Python 实现的 RAG 学习项目。当前问答入口从员工可见的模拟手册中检索证据，向 DeepSeek 发出请求并打印返回的回答。

## 本地运行

使用 Python 3.12，在仓库根目录运行：

```text
python -m app.main
```

Windows PowerShell 中可使用 `.\.venv\Scripts\python.exe -m app.main`。输入「账号锁定后，应该在哪里完成身份验证？」可查看模型根据手册摘录给出的回答。输入「考勤补签」可试验零命中。也可运行 `python tools/search_manuals.py` 启动同一个入口。

## 程序与资料

```text
.
├── app/                            # 问答程序
│   ├── __init__.py
│   ├── main.py                     # 接收输入、串联功能、显示结果
│   ├── knowledge_base/             # 加载清单、筛权限、解析和检索
│   │   ├── __init__.py
│   │   ├── manual_store.py
│   │   └── retrieval.py
│   └── llm/                        # 组织消息与配置模型客户端
│       ├── __init__.py
│       ├── prompts.py
│       └── model_client.py
├── data/                           # 项目使用的资料
│   ├── corpus/                     # 五本模拟 Markdown 手册
│   ├── manifest/
│   │   └── document_manifest.json  # 文件名、版本、权限和 SHA-256
│   └── evaluation/
│       ├── dev_cases.json
│       └── holdout_cases.json
├── tools/                        # 可以单独执行的辅助程序
│   ├── search_manuals.py            # 问答的辅助启动入口
│   ├── corpus/
│   │   └── read_manifest.py        # 查看一本手册的读取过程
│   └── evaluation/
│       ├── read_eval.py            # 显示开发题的标注证据
│       └── check_eval.py           # 检查题号、分组和可答性
├── requirements.txt                # 模型客户端依赖
├── .vscode/settings.json           # Windows 上的 VS Code 练习配置
├── .gitignore                      # 排除虚拟环境、缓存和本机配置
├── .gitattributes                  # 保留手册原始字节，供哈希校验
└── README.md                       # 项目说明
```

## 当前数据流

1. `app/main.py` 调用 `app/knowledge_base/manual_store.py`。它读取 `data/manifest/document_manifest.json`，先按权限从五份文档记录中选出四本员工可见手册，再从 `data/corpus/` 读取正文并提取带出处的片段。
2. `app/main.py` 把员工问题和片段交给 `app/knowledge_base/retrieval.py`，最多选出两条摘录。零命中时，入口输出本地提示。
3. `app/llm/prompts.py` 给摘录编号，把规则、问题和摘录组织成 `messages`，交给 `app/llm/model_client.py` 发送，再由入口打印模型返回的回答。
4. 查验资料时，可单独运行 `tools/corpus/read_manifest.py`，读取手册清单和对应 Markdown。评测脚本从 `data/evaluation/` 读取题集。

## 配置模型服务

在项目根目录运行 `python -m pip install -r requirements.txt` 安装依赖。配置 `DEEPSEEK_API_KEY` 时，可将 `.env.example` 复制为 `.env` 并填入自己的密钥，也可通过终端环境变量提供。程序优先读取终端环境变量，其次读取项目根目录的 `.env`。

`.env.example` 是可提交的配置模板。真实密钥保存在本地 `.env` 或终端环境中，仓库的 `.gitignore` 会排除 `.env`。

## 检查题集

```text
python tools/evaluation/check_eval.py
```

预期输出为 `dev: 8 道` 和 `holdout: 2 道`。两份题集和标注证据用于单独核对问答结果。

## 公开发布前

示例语料和题集按模拟资料维护。公开前核对待提交内容及 Git 历史中的密钥、真实工单和内部材料，并确认希望采用的开源许可证。
