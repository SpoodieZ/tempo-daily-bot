import json
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from utils import tempo_post, send_telegram, md_to_html

PERPLEXITY_URL = "https://perplexity.mpp.paywithlocus.com/perplexity/chat"


def main():
    body = {
        "model": "sonar",
        "messages": [{
            "role": "user",
            "content": (
                "Liệt kê 5-7 thương vụ gọi vốn nổi bật nhất trong 24-72 giờ qua "
                "trong lĩnh vực crypto, Web3, AI hoặc tech startup.\n\n"
                "Trình bày mỗi thương vụ theo dạng:\n"
                "🏢 Tên công ty — Số tiền — Vòng (Seed/A/B...)\n"
                "📌 Lĩnh vực: ...\n"
                "💼 Quỹ dẫn đầu: ...\n\n"
                "Yêu cầu: viết bằng tiếng Việt, KHÔNG dùng bảng, KHÔNG dùng **bold**, "
                "KHÔNG có số trích dẫn [1][2], ngắn gọn rõ ràng."
            )
        }]
    }
    raw = tempo_post(PERPLEXITY_URL, body)
    content = json.loads(raw)["data"]["choices"][0]["message"]["content"]
    content = md_to_html(content)

    msg = f"💰 <b>Funding Rounds mới nhất</b>\n\n{content}"
    if len(msg) > 4000:
        msg = msg[:3997] + "..."
    send_telegram(msg)
    print("Funding rounds sent.")


if __name__ == "__main__":
    main()
