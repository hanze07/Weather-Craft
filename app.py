import os
import gradio as gr
import requests
import json
import base64
import cv2
import numpy as np
from io import BytesIO
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("DOUBAO_API_KEY", "")
MODEL_ID = os.getenv("MODEL_ID", "ep-20260505141841-cjvk5")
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
        "watermark": True,
        "sequential_image_generation": "disabled"
    }
    
    # 如果有参考图片，转为 base64
    if reference_image is not None:
        if isinstance(reference_image, np.ndarray):
            pil_img = Image.fromarray(cv2.cvtColor(reference_image, cv2.COLOR_BGR2RGB))
        else:
            pil_img = reference_image
        
        buffered = BytesIO()
        pil_img.save(buffered, format="PNG")
        img_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
        payload["image"] = f"data:image/png;base64,{img_base64}"
    
    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            image_url = result["data"][0]["url"]
            return image_url, None
        else:
            return None, f"API 错误: {response.status_code}"
    except Exception as e:
        return None, f"请求失败: {str(e)}"

def download_image(url):
    try:
        response = requests.get(url, timeout=30)
        img = Image.open(BytesIO(response.content))
        return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    except Exception as e:
        return None

def enhance_prompt(user_input):
    return f"Transform this image to {user_input}. Photorealistic, high quality, 4K, preserve main composition."

session_history = []

def process_message(image, message, history_text):
    if image is None:
        yield None, "⚠️ 请先上传图片", history_text, ""
        return
    
    if not message or not message.strip():
        yield None, "⚠️ 请输入需求", history_text, ""
        return
    
    session_history.append(f"👤 {message}")
    yield None, "🎨 生成中...", "\n".join(session_history[-10:]), ""
    
    enhanced_prompt = enhance_prompt(message)
    result_url, error = generate_image_with_seedream(enhanced_prompt, image)
    
    if error:
        session_history.append(f"🤖 {error}")
        yield None, f"❌ {error}", "\n".join(session_history[-10:]), ""
        return
    
    result_img = download_image(result_url)
    if result_img is None:
        session_history.append(f"🤖 下载失败")
        yield None, "❌ 下载失败", "\n".join(session_history[-10:]), ""
        return
    
    session_history.append(f"🤖 已生成: {message}")
    yield result_img, "✅ 生成成功", "\n".join(session_history[-10:]), ""

def clear_all():
    global session_history
    session_history = []
    return None, None, "🔄 已重置", "", ""

# ========== 界面 ==========
with gr.Blocks(title="WeatherCraft AI") as demo:
    gr.Markdown("# 🌤️ WeatherCraft AI\n图片上传 → 描述天气 → AI 生成")
    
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
    
    send_btn.click(process_message, [input_img, msg, history_text], [output_img, status, history_text, msg])
    reset_btn.click(clear_all, [], [input_img, output_img, status, history_text, msg])

if __name__ == "__main__":
    demo.launch(share=True)
