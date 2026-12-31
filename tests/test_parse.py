from ai_client import FakeAI
from logic import polish

TEXT = "我從小就對電腦很有興趣，常常自己動手做一些小東西，也喜歡跟同學一起討論功課。" * 2


def test_建議超過三條只取前三條():
    reply = "改寫：這是改寫好的內容。\n" + "\n".join(f"建議：第{i}條建議" for i in range(1, 6))
    message, rewritten, suggestions = polish(TEXT, "正式", FakeAI(reply=reply))
    assert len(suggestions) == 3
    assert suggestions[0] == "第1條建議"
    assert suggestions[2] == "第3條建議"


def test_回覆沒有改寫標記():
    message, rewritten, suggestions = polish(TEXT, "正式", FakeAI(reply="這是一段沒有格式的回覆"))
    assert message == "AI 回覆格式不正確，請再試一次。"
    assert rewritten == ""
