import subprocess
import json
import os
import urllib.request

TEMPO = os.path.expanduser("~/.tempo/bin/tempo")
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
TELEGRAM_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]


def tempo_post(url, body):
    result = subprocess.run(
        [TEMPO, "request", "-j", "-X", "POST", "--json", json.dumps(body), url],
        capture_output=True, text=True
    )
    output = result.stdout.strip() or result.stderr.strip()
    if result.returncode != 0:
        raise RuntimeError(f"tempo request failed (rc={result.returncode}): {output}")
    return output


def send_telegram(message):
    payload = json.dumps({
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    }).encode()
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())
