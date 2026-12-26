"""向同一台机器上运行的 SGLang 服务发送一条对话请求。"""

import json
from pathlib import Path

from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:30000/v1",
    api_key="None",  # 本次 SGLang 服务未启用鉴权，SDK 需要一个占位值
)

response = client.chat.completions.create(
    model="Qwen/Qwen3-0.6B",
    messages=[{"role": "user", "content": "列举 3 个国家和它们的首都。"}],
    max_tokens=512,
    # extra_body={"chat_template_kwargs": {"enable_thinking": False}},
)

# 按实际返回的思考内容格式保存，避免两组实验互相覆盖
message = response.choices[0].message
if getattr(message, "reasoning_content", None) is not None:
    filename = "02_reasoning_separated.json"
elif "<think>" in (message.content or "") or "</think>" in (message.content or ""):
    filename = "01_reasoning_inline.json"
else:
    filename = "result_no_reasoning.json"

result_path = Path(__file__).with_name(filename)
result_path.write_text(
    json.dumps(response.model_dump(), ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)
