from ai_client import FakeAI
from logic import polish


def test_太短():
    message, rewritten, suggestions = polish("我喜歡寫程式。", "正式", FakeAI())
    assert message == "內容太短，請至少寫 50 字。"
    assert rewritten == ""


def test_太長():
    message, rewritten, suggestions = polish("我" * 801, "正式", FakeAI())
    assert message == "內容太長，請在 800 字以內。"
    assert rewritten == ""
