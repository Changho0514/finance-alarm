"""
글로벌 증시 뉴스 브리핑 봇 - 메인 실행 파일
한국, 미국, 중국, 유럽 증시 뉴스를 수집하고 AI로 요약하여 텔레그램으로 전송합니다.
"""

import logging
from datetime import datetime

from news_collector import (
    get_all_market_news,
    get_us_market_news,
    get_korea_market_news,
    format_news_for_ai
)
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
    일일 글로벌 증시 브리핑을 실행합니다.
    """
    logger.info("=== 글로벌 증시 브리핑 시작 ===")

    # 1. 뉴스 수집
    logger.info("글로벌 증시 뉴스 수집 중...")
    all_news = get_all_market_news()

    total_count = sum(len(articles) for articles in all_news.values())
    logger.info(f"총 {total_count}개 뉴스 수집 완료")

    if total_count == 0:
        logger.warning("수집된 뉴스가 없습니다.")
        send_message("⚠️ 오늘의 증시 뉴스를 수집하지 못했습니다.")
        return False

    # 2. AI 요약
    logger.info("AI 요약 생성 중...")
    news_text = format_news_for_ai(all_news)
    summary_result = summarize_news(news_text)

    # 3. 텔레그램 전송
    logger.info("텔레그램 전송 중...")
    success = send_news_summary(summary_result)

    if success:
        logger.info("글로벌 증시 브리핑 전송 완료!")
    else:
        logger.error("텔레그램 전송 실패")

    return success


def run_sentiment_check():
    """
    빠른 글로벌 시장 심리 체크를 실행합니다.
    """
    logger.info("=== 글로벌 시장 심리 체크 ===")

    # 미국 + 한국 뉴스 수집
    us_news = get_us_market_news(3)
    kr_news = get_korea_market_news(3)

    if not us_news and not kr_news:
        logger.warning("뉴스 수집 실패")
        return None

    # 감성 분석
    news_dict = {"🇺🇸 미국": us_news, "🇰🇷 한국": kr_news}
    news_text = format_news_for_ai(news_dict)
    sentiment = analyze_sentiment_only(news_text)

    logger.info(f"심리: {sentiment.get('sentiment')}, 점수: {sentiment.get('score')}")

    # 극단적인 심리일 경우 알림
    score = sentiment.get('score', 0)
    if abs(score) >= 50:
        sentiment_label = sentiment.get('sentiment', '분석중')
        content = f"""심리 점수: {score}
🇺🇸 미국: {sentiment.get('us', '-')}
🇰🇷 한국: {sentiment.get('kr', '-')}
📝 {sentiment.get('reason', '분석중')}"""

        send_quick_alert(
            title=f"글로벌 시장 심리: {sentiment_label}",
            content=content,
            sentiment=sentiment_label
        )

    return sentiment


def run_scheduler():
    """
    실시간 스케줄러 모드
    설정된 시간에 자동으로 브리핑을 실행합니다.
    """
    import schedule
    import time

    logger.info("🤖 뉴스봇 스케줄러 시작!")
    send_message("🤖 뉴스봇 스케줄러가 시작되었습니다!")

    # 스케줄 설정 (원하는 시간으로 수정 가능)
    schedule.every().day.at("08:00").do(run_daily_briefing)  # 아침 8시
    schedule.every().day.at("18:00").do(run_daily_briefing)  # 저녁 6시

    # 매 4시간마다 감성 체크 (선택사항)
    # schedule.every(4).hours.do(run_sentiment_check)

    logger.info("📅 스케줄 등록 완료:")
    logger.info("  - 매일 08:00 브리핑")
    logger.info("  - 매일 18:00 브리핑")

    # 무한 루프로 스케줄 실행
    while True:
        schedule.run_pending()
        time.sleep(60)  # 1분마다 체크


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

        elif command == "scheduler":
            # 실시간 스케줄러 모드
            run_scheduler()

        else:
            print(f"알 수 없는 명령어: {command}")
            print("사용법: python main.py [briefing|sentiment|test|scheduler]")

    else:
        # 기본: 일일 브리핑
        run_daily_briefing()
