# hw02 作业说明

## 任务一：论文导读（GPT-4V 多模态模型）
1.  **论文来源**：《The Dawn of LMMs: Preliminary Explorations with GPT-4V(ision)》（arXiv:2309.17421）
2.  **导读生成**：使用 DeepSeek 大模型生成导读框架，手动润色内容并补充配图。
3.  **配图说明**：
    -   配图存放于 `images/` 文件夹，包含 `gpt4v_architecture.png`（核心架构图）和 `gpt4v_performance.png`（性能对比表）。
    -   在 `paper_guide.md` 中通过 Markdown 语法 `![GPT-4V 核心架构](images/gpt4v_architecture.png)` 插入图片。
4.  **导读核心内容**：
    -   研究背景：单一模态 LLM 存在瓶颈，人类认知是多模态融合。
    -   核心方法：视觉编码器 + 语言解码器端到端融合，跨模态对齐层，大规模多模态预训练。
    -   主要结果：通用视觉理解能力超越 SOTA，专业场景（公式、表格）准确率达 85% 以上。

---

## 任务二：DeepSeek Chatbot 实现
1.  **环境依赖**：
    -   Python 3.8+
    -   安装依赖：`pip install -r requirements.txt`
2.  **配置说明**：
    -   替换 `chatbot_deepseek.py` 中 `API_KEY` 为你的 DeepSeek 平台真实密钥。
    -   注意：需确保 DeepSeek 账号有可用余额或免费额度。
3.  **运行方式**：
    ```bash
    python chatbot_deepseek.py
    ```
4.  **功能说明**：
    -   支持多轮对话，模型可理解上下文。
    -   输入 `quit` 可退出对话。
    -   示例：
        ```
        你: 什么是 GPT-4V？
        Chatbot: GPT-4V 是 OpenAI 推出的多模态大模型，具备视觉与语言融合理解能力...
        ```