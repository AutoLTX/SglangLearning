- 如果想用reasoning分离，需要针对model加上参数，--reasoning-parser qwen3
- 这个用了的效果是，结果里面会把<think>的部分给拆开
```python
python3 -m sglang.launch_server \
    --model-path Qwen/Qwen3-0.6B \
    --host 0.0.0.0 \
    --port 30000 \
    --reasoning-parser qwen3
```
- 如果是model默认的输出是一堆logits（浮点数）每个数字代表模型对某个候选token的预测分数
- 如果没有sglang啥的。pytorch和transformers默认输出的就是这些。
- 但transformors自带的generate方法里也是可以让他转化成结果的。
- sglang里面本身有自带的Reasoning Parser部分。属于推理的后处理阶段。
- 训练过程中使用了think来标记输出。对于模型来说这部分也是token序列的一部分。
- model不会自动生成openai format的结果。模型生成token序列。SgLang负责解码和解析思考内容。并将结果组织成OpenAI兼容的API Response
- sglang里面Reasoning Parser如果极简的话。可以理解成类似于code里面，就是把<think></think>部分拆分的。然后替换成空。再单独存。但sglang里面比这复杂很多
- 启动的时候指定reasoning-parser的原因是因为不同模型输出可能不同。需要推理框架知道用哪种解析规则。