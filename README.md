# 🤖 AI-Driven Smart Code Refactor Agent

基于大语言模型的智能代码重构助手，自动检测代码坏味道并生成重构方案。

## ✨ 核心能力

- **静态代码分析**：基于 AST 解析识别过长方法、未使用变量、深层嵌套等常见问题
- **AI 驱动重构**：调用 DeepSeek API 生成优化后的代码方案
- **自动化闭环**：支持集成 CI/CD 流水线，重构后自动验证

## 🚀 快速开始

```bash
# 安装
pip install -r requirements.txt

# 设置 API Key
export DEEPSEEK_API_KEY="your-api-key"

# 运行扫描
python refactor_agent.py