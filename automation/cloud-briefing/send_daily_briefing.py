import os
import smtplib
from email.message import EmailMessage
from datetime import datetime
from zoneinfo import ZoneInfo

from openai import OpenAI

MODEL = os.getenv("OPENAI_MODEL", "gpt-5")
TZ = os.getenv("BRIEFING_TIMEZONE", "Europe/Budapest")
SUBJECT = os.getenv("EMAIL_SUBJECT", "Denni geopoliticky briefing")


def require_env(name: str) -> str:
    v = os.getenv(name)
    if not v:
        raise RuntimeError(f"Missing required env var: {name}")
    return v


def build_prompt(now_local: str) -> str:
    return f"""
Jsi analytik geopolitiky a ekonomiky. Vytvor dennI rannI briefing v cestine.
Aktualni lokalni cas: {now_local}.

Tata povinna temata propoj dohromady do jednoho obrazu:
1) valka na Ukrajine
2) konflikt Iran / Blizky vychod
3) americka ekonomika a politika a jejich dopad na svet
4) globalni ekonomika a bezpecnostni situace

Vystupni format (Markdown):
- Nadpis: "Denni geopoliticky briefing"
- Datum (Europe/Budapest)
- Sekce "Top 10 bodu (poslednich 24h)" - presne 10 bodu
  - U kazdeho bodu uved zdroj + datum
- Sekce "Hlavni rizika (3)" - presne 3 body
- Sekce "Co sledovat dnes (3)" - presne 3 body
- Sekce "Zdroje" - odkazy na pouzite zdroje

Pravidla kvality:
- Pouzivej aktualni informace, overene zdroje, konkretni data.
- Vyslovne oddel fakta od inferenci.
- Kdyz chybi nove informace, napis co se nezmenilo.
- Zachovej strucnost a kontext, ne zahlceni.
""".strip()


def generate_briefing() -> str:
    api_key = require_env("OPENAI_API_KEY")
    client = OpenAI(api_key=api_key)
    now_local = datetime.now(ZoneInfo(TZ)).strftime("%Y-%m-%d %H:%M %Z")
    prompt = build_prompt(now_local)

    response = client.responses.create(
        model=MODEL,
        input=prompt,
        tools=[{"type": "web_search"}],
    )

    text = getattr(response, "output_text", None)
    if not text:
        raise RuntimeError("Model did not return output_text")
    return text


def send_email(body: str) -> None:
    smtp_user = require_env("SMTP_USER")
    smtp_password = require_env("SMTP_APP_PASSWORD")
    smtp_to = os.getenv("SMTP_TO", smtp_user)
    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))

    msg = EmailMessage()
    msg["From"] = smtp_user
    msg["To"] = smtp_to
    msg["Subject"] = SUBJECT
    msg.set_content(body)

    with smtplib.SMTP(smtp_server, smtp_port, timeout=30) as server:
        server.starttls()
        server.login(smtp_user, smtp_password)
        server.send_message(msg)


def main() -> None:
    briefing = generate_briefing()
    out_path = os.getenv("BRIEFING_OUTPUT_PATH", "automation/cloud-briefing/latest-briefing.md")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(briefing)
    send_email(briefing)
    print("BRIEFING_SENT")


if __name__ == "__main__":
    main()
