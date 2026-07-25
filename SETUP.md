# 🌤️ WeatherCraft AI — 完整部署指南

## 项目简介

智能图像天气转换工具。上传任意图片，用自然语言描述你想要的天气效果，AI 即可生成对应风格的图片。

**技术栈：** Gradio（界面）+ 豆包 Seedream（图像生成）

---

## 📋 环境要求

| 项目 | 要求 |
|------|------|
| 操作系统 | Windows 10/11 或 Linux/macOS |
| Python | 3.8 及以上 |
| 网络 | 能正常访问火山引擎 API |
| 依赖 | 见 `requirements.txt` |

---

## 🚀 一键部署（Windows）

### 第 1 步：获取代码

```bash
git clone <仓库地址>
cd WeatherCraft
```

> 如果没有 Git，也可以直接下载 ZIP 压缩包解压。

### 第 2 步：创建配置文件

```bash
copy .env.example .env
```

### 第 3 步：编辑 .env 文件

用记事本打开 `.env`，填入你的豆包 API Key：

```
DOUBAO_API_KEY=ark-你的真实密钥
MODEL_ID=ep-20260505141841-cjvk5
```

> **如何获取 API Key？**
> 1. 登录火山引擎方舟平台：https://console.volcengine.com/ark
> 2. 创建推理接入点，选择 Seedream 模型
> 3. 获取接入点 ID 和 API Key

### 第 4 步：双击运行

双击 `run.bat`，脚本会自动完成以下操作：

```
[1/3] 检查依赖  → 自动 pip install -r requirements.txt
[2/3] 检查配置  → 确认 .env 文件存在
[3/3] 启动应用  → 运行 python app.py
```

启动后终端会显示访问地址（如 `http://127.0.0.1:7860`），用浏览器打开即可使用。

---

## 🐧 手动部署（Linux / macOS）

### 第 1 步：获取代码

```bash
git clone <仓库地址>
cd WeatherCraft
```

### 第 2 步：创建并编辑配置

```bash
cp .env.example .env
vim .env  # 或 nano .env，填入 DOUBAO_API_KEY
```

### 第 3 步：安装依赖

```bash
pip install -r requirements.txt
```

### 第 4 步：启动

```bash
python app.py
```

---

## ⚙️ 配置变量说明

| 环境变量 | 必填 | 说明 | 示例 |
|----------|------|------|------|
| `DOUBAO_API_KEY` | ✅ 是 | 豆包 API 密钥 | `ark-xxxxx-xxxxx` |
| `MODEL_ID` | 否 | 推理接入点 ID，已有默认值 | `ep-20260505141841-cjvk5` |

---

## 🧪 验证部署是否成功

1. 启动后浏览器访问显示的地址
2. 上传一张图片
3. 在输入框输入 `下着大雨的夜晚`
4. 点击 **生成**
5. 等待几秒后右侧应显示生成结果

---

## ❓ 常见问题

### Q: 启动报错 `ModuleNotFoundError`

```bash
pip install -r requirements.txt
```

如果还是有模块缺失，手动安装：

```bash
pip install gradio opencv-python numpy requests Pillow python-dotenv
```

### Q: 启动报错 `未找到 DOUBAO_API_KEY`

确保已执行以下步骤：

```bash
copy .env.example .env
```

然后用文本编辑器打开 `.env`，将 `DOUBAO_API_KEY=你的API密钥` 中的 `你的API密钥` 替换为真实的密钥。

### Q: 界面无法访问

- 确认防火墙没有阻止 7860 端口
- 加 `--server-name=0.0.0.0` 允许局域网访问：
  ```bash
  python app.py --server-name=0.0.0.0
  ```

### Q: API 返回 401 错误

- 检查 API Key 是否正确
- 检查 API Key 是否过期
- 确认方舟平台中该接入点状态正常

### Q: 启动报错 `cannot import name 'HfFolder' from 'huggingface_hub'`

`huggingface-hub` 0.28.0+ 移除了 `HfFolder`，导致旧版 gradio 启动失败。解决方法：

```bash
pip install --upgrade gradio
```

或降级 huggingface-hub：

```bash
pip install "huggingface-hub==0.27.1"
```

> `run.bat` 已内置自动检测和修复，正常情况下无需手动处理。

### Q: 依赖冲突频繁

建议使用虚拟环境隔离依赖：

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/macOS
pip install -r requirements.txt
```

`run.bat` 启动时会检测并提示是否运行在全局环境中。

---

## 📁 项目文件结构

```
WeatherCraft/
├── .env.example      # 环境变量模板（供复制用）
├── .gitignore        # Git 忽略规则
├── app.py            # 主程序入口
├── LICENSE           # 许可证
├── README.md         # 项目说明
├── requirements.txt  # Python 依赖列表
├── run.bat           # Windows 一键启动脚本
└── SETUP.md          # 本部署指南
```
