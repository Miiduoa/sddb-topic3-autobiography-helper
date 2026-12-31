"""介面層：Gradio 網頁畫面。

這一層只負責畫面與把使用者的輸入交給應用邏輯層：
- 不呼叫 Groq、不寫檢查輸入的規則（規則都在 logic.py）
"""

import gradio as gr

import config
from ai_client import GroqAI
from logic import polish


def on_polish(text, tone):
    """按下按鈕時執行：呼叫邏輯層，回傳要顯示的訊息、改寫結果與建議。"""
    message, rewritten, suggestions = polish(text, tone, ai)
    suggestion_text = "\n".join(
        f"{i}. {s}" for i, s in enumerate(suggestions, start=1)
    )
    return message, rewritten, suggestion_text


ai = GroqAI()

with gr.Blocks(title="AI 自傳修飾小幫手") as demo:
    gr.Markdown("使用說明：貼上自傳全文，選擇語氣後按下按鈕，即可得到改寫結果與修改建議。")
    gr.Markdown("# AI 自傳修飾小幫手")
    gr.Markdown(
        f"貼上一段自傳或申請動機（{config.MIN_LENGTH}–{config.MAX_LENGTH} 字），"
        "選擇語氣，AI 會幫你改寫成更通順的版本，並給出修改建議。"
    )
    input_text = gr.Textbox(
        label="原文",
        placeholder="請在這裡貼上你的自傳或申請動機…",
        lines=10,
    )
    tone_dropdown = gr.Dropdown(
        choices=config.TONES,
        value=config.TONES[0],
        label="語氣",
    )
    polish_button = gr.Button("開始修飾")
    message_output = gr.Textbox(label="結果訊息", interactive=False)
    rewritten_output = gr.Textbox(label="改寫結果", lines=10, interactive=False)
    suggestion_output = gr.Textbox(label="修改建議", lines=5, interactive=False)
    polish_button.click(
        fn=on_polish,
        inputs=[input_text, tone_dropdown],
        outputs=[message_output, rewritten_output, suggestion_output],
    )

if __name__ == "__main__":
    demo.launch()
