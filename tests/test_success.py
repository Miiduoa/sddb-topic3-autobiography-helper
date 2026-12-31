from ai_client import FakeAI
from logic import polish

TEXT = "我從小就對電腦很有興趣，常常自己動手做一些小東西，也喜歡跟同學一起討論功課。" * 2


def test_成功訊息():
    message, rewritten, suggestions = polish(TEXT, "正式", FakeAI())
    assert message == "改寫完成，共 26 字。送出前請再自己讀一遍。"
    assert rewritten != ""
    assert len(suggestions) == 3


def test_改寫後太長的提醒():
    reply = "改寫：" + "長" * 80 + "\n建議：內容可以再精簡一點"
    text = "我" * 50
    message, rewritten, suggestions = polish(text, "親切", FakeAI(reply=reply))
    assert message == "改寫完成，共 80 字。改寫後比原文長很多，請確認內容。送出前請再自己讀一遍。"
