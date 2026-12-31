"""設定層：只放常數，不放任何邏輯。"""

# 可以選擇的語氣
TONES = ["正式", "親切", "簡潔", "熱情", "謙虛", "自信"]

# 原文字數下限與上限（不算空白和換行）
MIN_LENGTH = 50
MAX_LENGTH = 800

# 修改建議的條數
SUGGESTION_COUNT = 3

# AI 服務與模型
AI_PROVIDER = "Groq"
MODEL = "openai/gpt-oss-20b"
