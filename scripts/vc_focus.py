import json
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from utils import tempo_post, send_telegram

PERPLEXITY_URL = "https://perplexity.mpp.paywithlocus.com/perplexity/chat"


def main():
    body = {
        "model": "sonar",
        "messages": [
            {
                "role": "user",
                "content": (
                    "Dựa trên các thương vụ đầu tư và tin tức mới nhất trong tuần này, "
                    "các quỹ VC lớn (a16z, Sequoia, Paradigm, Binance Labs, Coinbase Ventures, v.v.) "
                    "đang tập trung đầu tư vào những lĩnh vực nào? "
                    "Phân tích ngắn gọn 4-6 lĩnh vực hot nhất, có dẫn chứng cụ thể. "
                    "Viết bằng tiếng Việt, dùng emoji, trình bày rõ ràng theo từng lĩnh vực."
                )
            }
        ]
    }
    raw = tempo_post(PERPLEXITY_URL, body)

    content = ""
    try:
        data = json.loads(raw) if raw.strip().startswith("{") else {}
        content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
    except Exception:
        pass

    if not content:
        import re
        m = re.search(r'content:\s*["\']?(.+?)(?:["\']?\s*$)', raw, re.DOTALL)
        content = m.group(1).strip()[:1000] if m else raw.strip()[:1000]

    msg = f"🏦 <b>VC đang focus lĩnh vực nào?</b>\n\n{content}"

    if len(msg) > 4000:
        msg = msg[:3997] + "..."

    send_telegram(msg)
    print("VC focus sent.")


if __name__ == "__main__":
    main()
