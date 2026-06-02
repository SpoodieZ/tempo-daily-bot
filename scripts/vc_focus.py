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
                "Dựa trên các thương vụ đầu tư tuần này, các quỹ VC lớn "
                "(a16z, Sequoia, Paradigm, Binance Labs, Coinbase Ventures...) "
                "đang tập trung vào những lĩnh vực nào?\n\n"
                "Trình bày 4-5 lĩnh vực theo dạng:\n"
                "🔹 Tên lĩnh vực\n"
                "→ Lý do hot + dẫn chứng thương vụ cụ thể\n\n"
                "Yêu cầu: viết bằng tiếng Việt, KHÔNG dùng bảng, KHÔNG dùng **bold**, "
                "KHÔNG có số trích dẫn [1][2], ngắn gọn súc tích."
            )
        }]
    }
    raw = tempo_post(PERPLEXITY_URL, body)
    content = json.loads(raw)["data"]["choices"][0]["message"]["content"]
    content = md_to_html(content)

    msg = f"🏦 <b>VC đang focus lĩnh vực nào?</b>\n\n{content}"
    if len(msg) > 4000:
        msg = msg[:3997] + "..."
    send_telegram(msg)
    print("VC focus sent.")


if __name__ == "__main__":
    main()
