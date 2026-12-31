"""應用邏輯層：檢查輸入、計算字數、把 AI 的回覆整理成改寫結果與建議。

這一層不 import groq、不 import gradio；
AI 物件由外面傳入（真的 AI 或假的 AI 都可以）。
"""

import re

import config

REWRITE_MARK = "改寫："
SUGGESTION_MARK = "建議："


def count_chars(text):
    """計算字數：去掉所有空白與換行後，剩下的字元數。"""
    if not text:
        return 0
    return len(re.sub(r"\s", "", text))


def parse_reply(reply):
    """把 AI 的回覆整理成 (改寫結果, 建議清單)。

    回覆裡沒有「改寫：」時回傳 None。
    建議超過設定的條數時只取前幾條；不足就照實際條數。
    """
    if reply is None or REWRITE_MARK not in reply:
        return None

    after = reply.split(REWRITE_MARK, 1)[1]
    lines = after.splitlines()

    rewritten_lines = []
    suggestions = []
    in_suggestions = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith(SUGGESTION_MARK):
            in_suggestions = True
            content = stripped[len(SUGGESTION_MARK):].strip()
            if content:
                suggestions.append(content)
        elif not in_suggestions:
            rewritten_lines.append(line)

    rewritten = "\n".join(rewritten_lines).strip()
    suggestions = suggestions[: config.SUGGESTION_COUNT]
    return rewritten, suggestions


def polish(text, tone, ai):
    """執行完整的修飾流程。

    回傳 (訊息, 改寫結果, 建議清單)；失敗時改寫結果為空字串、建議為空清單。
    檢查順序：空白 → 太短 → 太長 → 語氣 → 呼叫 AI → 回覆格式。
    """
    if text is None or text.strip() == "":
        return "請先貼上自傳內容。", "", []

    original_count = count_chars(text)
    if original_count < config.MIN_LENGTH:
        return "內容太短，請至少寫 50 字。", "", []
    if original_count > config.MAX_LENGTH:
        return "內容太長，請在 800 字以內。", "", []

    if tone not in config.TONES:
        return "請選擇語氣。", "", []

    try:
        reply = ai.rewrite(text, tone)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。", "", []

    parsed = parse_reply(reply)
    if parsed is None:
        return "AI 回覆格式不正確，請再試一次。", "", []
    rewritten, suggestions = parsed

    rewritten_count = count_chars(rewritten)
    if rewritten_count > original_count * 1.5:
        message = f"改寫完成，共 {rewritten_count} 字。改寫後比原文長很多，請確認內容。送出前請再自己讀一遍。"
    else:
        message = f"改寫完成，共 {rewritten_count} 字。送出前請再自己讀一遍。"
    return message, rewritten, suggestions
