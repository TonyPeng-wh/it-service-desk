import os

from openai import OpenAI


def create_client():
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise RuntimeError("当前终端缺少 DEEPSEEK_API_KEY。")

    return OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com",
        timeout=20.0,
        max_retries=0,
    )
