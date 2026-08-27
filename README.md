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

## 🖥️ 在其他电脑上从 0 部署

**前置条件**
- 安装 Python 3.8+（装时勾选 "Add Python to PATH"）
- 能联网访问火山引擎 API
- 已准备好豆包 API Key（火山引擎方舟 `https://console.volcengine.com/ark` 创建 Seedream 接入点获取）

**第 1 步：拿到代码**
```bash
git clone https://github.com/hanze07/Weather-Craft.git
cd WeatherCraft
```
（或直接拷贝本文件夹，**注意 `.env` 不会被拷贝，需另行配置**）

**第 2 步：写配置**
```bash
copy .env.example .env        # Windows
# cp .env.example .env       # Linux/macOS
```
记事本打开 `.env`，填入：
```
DOUBAO_API_KEY=ark-你的真实密钥
MODEL_ID=ep-20260505141841-cjvk5
```

**第 3 步：装依赖（建议虚拟环境）**
```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/macOS
pip install -r requirements.txt
```

**第 4 步：启动**
- Windows 一键：双击 `run.bat`
- 手动：`python app.py`

**第 5 步：使用**
浏览器打开终端显示的 `http://127.0.0.1:7860` → 上传图片 → 输入天气描述（如 `蓝天白云`）→ 点「生成」。

> 公网分享：运行前 `set SHARE=true`（Linux/macOS `export SHARE=true`）再启动，会生成 `*.gradio.live` 临时链接，**用完即关**。

**排错**
- 版本不兼容：`pip install --upgrade gradio gradio_client`（本项目用 gradio 6.x）
- `ModuleNotFoundError`：`pip install -r requirements.txt`
- API 返回 401：检查 Key 是否正确/过期、接入点状态是否正常

## ⚙️ 配置说明

| 变量 | 说明 | 示例 |
|------|------|------|
| `DOUBAO_API_KEY` | 豆包 API 密钥 | `ark-xxxxx` |
| `MODEL_ID` | 推理接入点 ID | `ep-20260505141841-cjvk5` |
| `SHARE` | 设为 `true` 可开启公网分享（默认关闭，仅本地访问） | `true` |

> 应用默认只在本机 `http://127.0.0.1:7860` 运行，不会对外暴露。仅在确实需要远程访问时设置 `SHARE=true`。

> ⚠️ `.env` 文件已被 `.gitignore` 忽略，不会被上传到仓库，请放心填写。

## 🐛 常见问题

### 启动时报错 `argument of type 'bool' is not iterable` / 版本不兼容

这是 `gradio` 与 `gradio_client` 版本不匹配导致的。请确保两者版本一致：

```bash
pip install --upgrade gradio gradio_client
```

> 本项目使用 gradio 6.x。若从旧版本（5.x）升级，请同时升级 `gradio_client`，否则 `/info` 接口会崩溃。

### 启动报错 `ModuleNotFoundError`

```bash
pip install -r requirements.txt
```

### 界面无法访问

- 确认防火墙没有阻止 7860 端口
- 加 `--server-name=0.0.0.0` 允许局域网访问：
  ```bash
  python app.py --server-name=0.0.0.0
  ```

### API 返回 401 错误

- 检查 API Key 是否正确 / 是否过期
- 确认火山引擎方舟平台中该接入点状态正常