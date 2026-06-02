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
                    "Liệt kê 5-8 thương vụ gọi vốn (funding rounds) nổi bật nhất trong 24-48 giờ qua "
                    "trong lĩnh vực crypto, Web3, AI hoặc tech startup. "
                    "Với mỗi thương vụ, cho biết: tên công ty, số tiền gọi được, vòng gọi vốn (Seed/Series A/B...), "
                    "lĩnh vực, và quỹ đầu tư chính. "
                    "Viết bằng tiếng Việt, định dạng rõ ràng với emoji. "
                    "Nếu không có tin mới trong 24h thì lấy tin trong 72h gần nhất."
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

    msg = f"💰 <b>Funding Rounds mới nhất</b>\n\n{content}"

    # Telegram has 4096 char limit
    if len(msg) > 4000:
        msg = msg[:3997] + "..."

    send_telegram(msg)
    print("Funding rounds sent.")


if __name__ == "__main__":
    main()
