from ai_client import FakeAI
from logic import polish


def test_polish_成功路徑():
    text = "我從小在台中長大，高中時開始對資訊領域有興趣，也參加過幾次校內的專題比賽。" * 2
    message, rewritten, suggestions = polish(text, "正式", FakeAI())
    assert message.startswith("改寫完成，共")
    assert rewritten != ""
    assert len(suggestions) == 3
