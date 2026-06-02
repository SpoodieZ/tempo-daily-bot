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
                    "Hãy chia sẻ 1 sự kiện thú vị, bất ngờ hoặc ít người biết về khoa học, lịch sử, "
                    "tự nhiên hoặc công nghệ. Viết bằng tiếng Việt, ngắn gọn 2-4 câu, sinh động và hấp dẫn. "
                    "Không mở đầu bằng 'Đây là' hay 'Hôm nay'. Bắt đầu thẳng vào sự kiện."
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
        content = m.group(1).strip()[:500] if m else raw.strip()[:500]

    msg = f"💡 <b>Fact của ngày hôm nay</b>\n\n{content}"
    send_telegram(msg)
    print("Fact sent.")


if __name__ == "__main__":
    main()
