# 小红书知识点卡片自动生成器

这是一个基于大模型（DeepSeek）和 Playwright 的小红书排版出图自动化工具。
可以将零散的文本草稿，一键转化为排版精美、格式统一的小红书图文卡片。

## 核心流程
1. **结构化提取**：调用 DeepSeek API 将口语化草稿提取为 JSON 格式（包含释义、接续、例句等）。
2. **自动化渲染**：使用 Jinja2 注入 HTML 模板，并通过 Playwright 无头浏览器截取 3:4 比例的高清图片。

## 快速开始
1. 安装依赖：`pip install -r requirements.txt`
2. 安装浏览器内核：`playwright install chromium`
3. 在 `extractor.py` 中填入你的 DeepSeek API Key。
4. 运行代码，即可在当前目录生成高清卡片。