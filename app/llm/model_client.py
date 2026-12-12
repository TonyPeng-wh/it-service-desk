import os
from pathlib import Path

from dotenv import dotenv_values
from openai import OpenAI


def create_client():
    api_key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        env_path = Path(__file__).resolve().parents[2] / ".env"
        config = dotenv_values(env_path, interpolate=False)
        api_key = (config.get("DEEPSEEK_API_KEY") or "").strip()

    if not api_key:
        raise RuntimeError("请在项目根目录的 .env 或终端环境变量中配置 DEEPSEEK_API_KEY。")

    return OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com",
        timeout=20.0,
        max_retries=0,
    )


def generate_answer(messages):
    client = create_client()

    response = client.responses.create(
        model="deepseek-flash",
        input=messages,
        reasoning={"effort": "none"},
        max_output_tokens=256,
    )

    return response.output_text