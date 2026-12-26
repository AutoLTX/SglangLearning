# 跑起来以后的经验
```python
{
  "prompt_tokens": 13,
  "completion_tokens": 201,
  "total_tokens": 214
}
```
# AI Infra side
- Prefill阶段是prompt_token，对应的13 Tokens
- Decode阶段是逐渐生成回答，对应的completion_token，对应的201 Tokens
- <think></think>中间的是模型生成的思考文件