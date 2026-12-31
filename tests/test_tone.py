from ai_client import FakeAI
from logic import polish

TEXT = "我從小就對電腦很有興趣，常常自己動手做一些小東西，也喜歡跟同學一起討論功課。" * 2


def test_語氣不在清單裡():
    message, rewritten, suggestions = polish(TEXT, "隨便", FakeAI())
    assert message == "請選擇語氣。"
    assert rewritten == ""
    assert suggestions == []
