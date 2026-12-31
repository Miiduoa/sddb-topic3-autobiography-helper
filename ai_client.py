"""AI 呼叫層：讀取 API key、組出給 AI 的指令、呼叫 Groq。

這一層只負責「呼叫 AI 並拿到原始回覆文字」：
- 不檢查輸入、不解析回覆（解析是應用邏輯層的工作）
- 不處理畫面
另外提供 FakeAI（假的 AI），讓測試不用真的呼叫 AI 就能跑。
"""

import os

from dotenv import load_dotenv
from groq import Groq

import config


def build_prompt(text, tone):
    """組出給 AI 的指令，要求 AI 依照固定格式回覆。"""
    return (
        f"請把下面這段自傳改寫成更通順的版本，語氣要「{tone}」。\n"
        "回覆格式規定：\n"
        "1. 先寫「改寫：」，接著寫改寫後的全文（可以分段）。\n"
        f"2. 改寫全文寫完後，給 {config.SUGGESTION_COUNT} 條修改建議，"
        "每一條建議獨立一行，並且以「建議：」開頭。\n"
        "3. 不要加上其他說明文字。\n"
        "4. 不要捏造原文沒有的經歷。\n"
        "\n"
        "原文如下：\n"
        f"{text}"
    )


class GroqAI:
    """真的 AI：透過 Groq API 呼叫模型。"""

    def __init__(self, api_key=None):
        load_dotenv()
        self.api_key = api_key or os.environ.get("GROQ_API_KEY", "")
        self.client = Groq(api_key=self.api_key)

    def rewrite(self, text, tone):
        """把原文和語氣送給 AI，回傳 AI 的原始回覆文字。"""
        response = self.client.chat.completions.create(
            model=config.MODEL,
            messages=[{"role": "user", "content": build_prompt(text, tone)}],
        )
        return response.choices[0].message.content


class FakeAI:
    """假的 AI：不呼叫任何服務，直接回傳預先設定好的回覆，給測試使用。"""

    DEFAULT_REPLY = (
        "改寫：這是改寫後的自傳內容，句子比原文更通順，也更有條理。\n"
        "建議：第一段可以先點出自己的專長，讓讀者馬上抓住重點。\n"
        "建議：把經歷依照時間順序排列，讀起來會更清楚。\n"
        "建議：結尾可以呼應申請動機，說明自己未來的目標。"
    )

    def __init__(self, reply=None):
        self.reply = self.DEFAULT_REPLY if reply is None else reply

    def rewrite(self, text, tone):
        return self.reply
