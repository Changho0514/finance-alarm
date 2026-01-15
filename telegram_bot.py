"""
텔레그램 봇 모듈
뉴스 요약을 텔레그램으로 전송합니다.
"""

import os
import asyncio
import requests
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def send_message(message: str, parse_mode: str = "Markdown") -> bool:
    """
    텔레그램으로 메시지를 전송합니다.

    Args:
        message: 전송할 메시지
        parse_mode: 파싱 모드 (Markdown, HTML, None)

    Returns:
        성공 여부
    """
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("텔레그램 설정이 없습니다. .env 파일을 확인하세요.")
        return False

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

    # 메시지가 너무 길면 분할
    max_length = 4096
    messages = [message[i:i+max_length] for i in range(0, len(message), max_length)]

    success = True
    for msg in messages:
        payload = {
            "chat_id": TELEGRAM_CHAT_ID,
            "text": msg,
            "parse_mode": parse_mode
        }

        try:
            response = requests.post(url, json=payload, timeout=10)
            if not response.ok:
                print(f"텔레그램 전송 실패: {response.text}")
                # Markdown 파싱 실패시 일반 텍스트로 재시도
                if parse_mode == "Markdown":
                    payload["parse_mode"] = None
                    response = requests.post(url, json=payload, timeout=10)
                    if not response.ok:
                        success = False
                else:
                    success = False
        except Exception as e:
            print(f"텔레그램 전송 오류: {e}")
            success = False

    return success


def send_news_summary(summary_result: dict) -> bool:
    """
    뉴스 요약을 보기 좋게 포맷팅하여 전송합니다.
    """
    if not summary_result.get("success"):
        return send_message(f"뉴스 요약 실패\n{summary_result.get('content', '알 수 없는 오류')}")

    message = f"""
📰 *암호화폐 뉴스 브리핑*
🕐 {summary_result['timestamp']}

{summary_result['content']}

━━━━━━━━━━━━━━━━
🤖 _AI 뉴스봇이 자동 생성한 요약입니다_
"""

    return send_message(message)


def send_quick_alert(title: str, content: str, sentiment: str = "중립") -> bool:
    """
    빠른 알림을 전송합니다.
    """
    emoji = {
        "매우 긍정": "🚀",
        "긍정": "📈",
        "중립": "➡️",
        "부정": "📉",
        "매우 부정": "🔻"
    }.get(sentiment, "📊")

    message = f"""
{emoji} *{title}*

{content}
"""

    return send_message(message)


def get_chat_id():
    """
    봇의 chat_id를 확인합니다. (초기 설정용)
    봇에게 먼저 메시지를 보낸 후 이 함수를 실행하세요.
    """
    if not TELEGRAM_BOT_TOKEN:
        print("TELEGRAM_BOT_TOKEN이 설정되지 않았습니다.")
        return None

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/getUpdates"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        if data.get("result"):
            for update in data["result"]:
                chat = update.get("message", {}).get("chat", {})
                if chat:
                    print(f"Chat ID: {chat.get('id')}")
                    print(f"Username: {chat.get('username', 'N/A')}")
                    print(f"Type: {chat.get('type')}")
                    return chat.get("id")

        print("메시지가 없습니다. 봇에게 먼저 메시지를 보내주세요.")
        return None

    except Exception as e:
        print(f"오류: {e}")
        return None


if __name__ == "__main__":
    # Chat ID 확인
    print("=== Chat ID 확인 ===")
    chat_id = get_chat_id()

    if chat_id:
        # 테스트 메시지 전송
        print("\n=== 테스트 메시지 전송 ===")
        success = send_message("🤖 뉴스봇 테스트 메시지입니다!")
        print(f"전송 {'성공' if success else '실패'}")
