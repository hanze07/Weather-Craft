import os
import gradio as gr
import requests
import json
import base64
import numpy as np
from io import BytesIO
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("DOUBAO_API_KEY", "")
MODEL_ID = os.getenv("MODEL_ID", "ep-20260505141841-cjvk5")
WATERMARK = os.getenv("WATERMARK", "true").lower() not in ("0", "false", "no")
API_URL = "https://ark.cn-beijing.volces.com/api/v3/images/generations"

if not API_KEY:
    print("=" * 50)
    print("❌ 错误: 未找到 DOUBAO_API_KEY")
    print("=" * 50)
    print("请按以下步骤配置:")
    print("  1. 复制 .env.example 为 .env")
    print("     copy .env.example .env")
    print("  2. 编辑 .env 文件，填入你的 API Key")
    print("     DOUBAO_API_KEY=你的真实密钥")
    print("  3. 重新运行 python app.py")
    print("=" * 50)
    exit(1)


def generate_image_with_seedream(prompt, reference_image=None):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }

    payload = {
        "model": MODEL_ID,
        "prompt": prompt,
        "size": "2K",
        "response_format": "url",
        "watermark": WATERMARK,
        "sequential_image_generation": "disabled"
    }

    # 如果有参考图片，转为 base64（Gradio numpy 为 RGB，无需 cv2 转换）
    if reference_image is not None:
        if isinstance(reference_image, np.ndarray):
            pil_img = Image.fromarray(reference_image)
        else:
            pil_img = reference_image

        buffered = BytesIO()
        pil_img.save(buffered, format="PNG")
        img_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
        payload["image"] = f"data:image/png;base64,{img_base64}"

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=120)
        print(f"状态码: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            data = result.get("data")
            if not data or "url" not in data[0]:
                return None, f"API 返回异常: {result}"
            image_url = data[0]["url"]
            return image_url, None
        else:
            return None, f"API 错误: {response.status_code} - {response.text}"
    except Exception as e:
        return None, f"请求失败: {str(e)}"


def download_image(url):
    try:
        response = requests.get(url, timeout=60)
        img = Image.open(BytesIO(response.content))
        # Gradio numpy 期望 RGB，直接返回数组
        return np.array(img.convert("RGB"))
    except Exception as e:
        return None


def enhance_prompt(user_input):
    # 豆包 Seedream 原生支持中文，直接以用户描述为核心并补充风格约束
    return (
        f"{user_input}，写实摄影风格，高清4K，保持原图主要构图与主体不变，"
        f"将画面天气与天空改为所描述的效果，光线自然。"
    )


def process_message(image, message, history):
    if image is None:
        yield None, "⚠️ 请先上传图片", history, ""
        return

    if not message or not message.strip():
        yield None, "⚠️ 请输入需求", history, ""
        return

    history = history + [f"👤 {message}"]
    yield None, "🎨 生成中...", history, ""

    enhanced_prompt = enhance_prompt(message)
    result_url, error = generate_image_with_seedream(enhanced_prompt, image)

    if error:
        history = history + [f"🤖 {error}"]
        yield None, f"❌ {error}", history, ""
        return

    result_img = download_image(result_url)
    if result_img is None:
        history = history + ["🤖 下载失败"]
        yield None, "❌ 下载失败", history, ""
        return

    history = history + [f"🤖 已生成: {message}"]
    yield result_img, "✅ 生成成功", history, ""


def clear_all():
    return None, None, [], ""


# ========== 界面 ==========
with gr.Blocks(title="WeatherCraft AI") as demo:
    gr.Markdown("# 🌤️ WeatherCraft AI\n图片上传 → 描述天气 → AI 生成")

    history_state = gr.State([])

    with gr.Row():
        with gr.Column():
            input_img = gr.Image(type="numpy", label="📷 上传图片", height=300)
            msg = gr.Textbox(label="💬 描述天气效果", placeholder="例如：下着大雨的夜晚", lines=2)
            send_btn = gr.Button("✨ 生成", variant="primary")
            status = gr.Textbox(label="📢 状态", interactive=False, lines=2)
            reset_btn = gr.Button("🔄 重置")
        with gr.Column():
            output_img = gr.Image(type="numpy", label="🎯 AI 生成结果", height=300)
            history_text = gr.Textbox(label="📜 对话记录", lines=10, interactive=False)

    send_btn.click(
        process_message,
        [input_img, msg, history_state],
        [output_img, status, history_state, msg]
    )
    # 用 State 驱动 history_text 显示
    history_state.change(lambda h: "\n".join(h[-10:]), history_state, history_text)
    reset_btn.click(clear_all, [], [input_img, output_img, status, history_text, msg])

    # 重置后清空 State
    reset_btn.click(lambda: [], None, history_state)

if __name__ == "__main__":
    # 默认不开启公网分享；如需公网访问，设置环境变量 SHARE=true
    share = os.getenv("SHARE", "false").lower() in ("1", "true", "yes")
    demo.launch(share=share)
