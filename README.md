# 🌤️ WeatherCraft AI

智能图像天气转换助手 —— 上传图片，用自然语言描述你想要的天气效果，AI 会重新生成图片。

## ✨ 功能特点

- 上传任意图片
- 用自然语言描述天气效果（如"下着大雨的夜晚"、"雪后初晴的森林"）
- AI 自动理解需求并生成新图片
- 支持多轮对话反馈调整

## 🚀 快速开始

### 方式一：Windows 一键启动（推荐）

1. 克隆项目：
```bash
git clone <仓库地址>
cd WeatherCraft
```

2. 创建配置文件：
```bash
copy .env.example .env
```

3. 编辑 `.env` 文件，填入你的豆包 API Key：
```
DOUBAO_API_KEY=你的真实密钥
MODEL_ID=ep-20260505141841-cjvk5
```

4. 双击运行 `run.bat`，脚本会自动安装依赖并启动。

### 方式二：手动启动

```bash
git clone <仓库地址>
cd WeatherCraft
cp .env.example .env
# 编辑 .env 填入 API Key
pip install -r requirements.txt
python app.py
```

启动后浏览器访问终端显示的地址即可使用。

## ⚙️ 配置说明

| 变量 | 说明 | 示例 |
|------|------|------|
| `DOUBAO_API_KEY` | 豆包 API 密钥 | `ark-xxxxx` |
| `MODEL_ID` | 推理接入点 ID | `ep-20260505141841-cjvk5` |

> ⚠️ `.env` 文件已被 `.gitignore` 忽略，不会被上传到仓库，请放心填写。

## 🐛 常见问题

### 启动报错 `ImportError: cannot import name 'HfFolder' from 'huggingface_hub'`

这是 `huggingface-hub` 版本过高导致的兼容性问题。解决方法：

```bash
pip install --upgrade gradio
```

或者降级 `huggingface-hub`：

```bash
pip install "huggingface-hub==0.27.1"
```

> `run.bat` 已内置自动检测，会自动处理此问题。