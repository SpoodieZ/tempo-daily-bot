import json
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from utils import tempo_post, send_telegram

PERPLEXITY_URL = "https://perplexity.mpp.paywithlocus.com/perplexity/chat"


def main():
    body = {
        "model": "sonar",
        "messages": [{
            "role": "user",
            "content": (
                "Liệt kê 5-8 thương vụ gọi vốn (funding rounds) nổi bật nhất trong 24-48 giờ qua "
                "trong lĩnh vực crypto, Web3, AI hoặc tech startup. "
                "Với mỗi thương vụ cho biết: tên công ty, số tiền, vòng gọi vốn, lĩnh vực, quỹ đầu tư chính. "
                "Viết bằng tiếng Việt, dùng emoji, trình bày rõ ràng. "
                "Nếu không có tin mới trong 24h thì lấy trong 72h gần nhất."
            )
        }]
    }
    raw = tempo_post(PERPLEXITY_URL, body)
    data = json.loads(raw)
    content = data["choices"][0]["message"]["content"]

    msg = f"💰 <b>Funding Rounds mới nhất</b>\n\n{content}"
    if len(msg) > 4000:
        msg = msg[:3997] + "..."
    send_telegram(msg)
    print("Funding rounds sent.")


if __name__ == "__main__":
    main()
