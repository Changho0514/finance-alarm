"""
AI 뉴스 요약 봇 - 메인 실행 파일
암호화폐 뉴스를 수집하고 AI로 요약하여 텔레그램으로 전송합니다.
"""

import logging
from datetime import datetime

from news_collector import get_crypto_news, get_korean_crypto_news, format_news_for_ai
from summarizer import summarize_news, analyze_sentiment_only
from telegram_bot import send_news_summary, send_quick_alert, send_message

# 로깅 설정
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def run_daily_briefing():
    """
    일일 뉴스 브리핑을 실행합니다.
    """
    logger.info("=== 일일 뉴스 브리핑 시작 ===")

    # 1. 뉴스 수집
    logger.info("뉴스 수집 중...")

    # 영문 뉴스
    en_news = get_crypto_news(query="Bitcoin cryptocurrency market", num_results=8)
    logger.info(f"영문 뉴스 {len(en_news)}개 수집")

    # 한국 뉴스
    kr_news = get_korean_crypto_news(num_results=5)
    logger.info(f"한국 뉴스 {len(kr_news)}개 수집")

    # 전체 뉴스 합치기
    all_news = en_news + kr_news

    if not all_news:
        logger.warning("수집된 뉴스가 없습니다.")
        send_message("⚠️ 오늘의 뉴스를 수집하지 못했습니다.")
        return False

    # 2. AI 요약
    logger.info("AI 요약 생성 중...")
    news_text = format_news_for_ai(all_news)
    summary_result = summarize_news(news_text)

    # 3. 텔레그램 전송
    logger.info("텔레그램 전송 중...")
    success = send_news_summary(summary_result)

    if success:
        logger.info("일일 브리핑 전송 완료!")
    else:
        logger.error("텔레그램 전송 실패")

    return success


def run_sentiment_check():
    """
    빠른 시장 심리 체크를 실행합니다.
    """
    logger.info("=== 시장 심리 체크 ===")

    # 뉴스 수집
    news = get_crypto_news(query="Bitcoin price", num_results=5)

    if not news:
        logger.warning("뉴스 수집 실패")
        return None

    # 감성 분석
    news_text = format_news_for_ai(news)
    sentiment = analyze_sentiment_only(news_text)

    logger.info(f"심리: {sentiment.get('sentiment')}, 점수: {sentiment.get('score')}")

    # 극단적인 심리일 경우 알림
    score = sentiment.get('score', 0)
    if abs(score) >= 50:
        sentiment_label = sentiment.get('sentiment', '분석중')
        send_quick_alert(
            title=f"시장 심리 알림: {sentiment_label}",
            content=f"심리 점수: {score}\n근거: {sentiment.get('reason', '분석중')}",
            sentiment=sentiment_label
        )

    return sentiment


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        command = sys.argv[1]

        if command == "briefing":
            # 일일 브리핑
            run_daily_briefing()

        elif command == "sentiment":
            # 감성 체크
            run_sentiment_check()

        elif command == "test":
            # 테스트 메시지
            send_message("🤖 뉴스봇이 정상 작동 중입니다!")
            logger.info("테스트 메시지 전송 완료")

        else:
            print(f"알 수 없는 명령어: {command}")
            print("사용법: python main.py [briefing|sentiment|test]")

    else:
        # 기본: 일일 브리핑
        run_daily_briefing()
