"""
뉴스 수집 모듈
Google News RSS를 사용하여 글로벌 증시 뉴스를 수집합니다.
(무료, API 키 불필요)
"""

import feedparser
from datetime import datetime
from urllib.parse import quote


def _fetch_news_rss(query: str, hl: str = "ko", gl: str = "KR", num_results: int = 5) -> list:
    """
    Google News RSS로 뉴스 수집

    Args:
        query: 검색 키워드
        hl: 언어 코드 (ko, en, zh-CN 등)
        gl: 국가 코드 (KR, US, CN 등)
        num_results: 가져올 뉴스 개수
    """
    # URL 인코딩된 쿼리로 RSS 피드 생성
    encoded_query = quote(query)
    rss_url = f"https://news.google.com/rss/search?q={encoded_query}&hl={hl}&gl={gl}&ceid={gl}:{hl}"

    try:
        feed = feedparser.parse(rss_url)

        if not feed.entries:
            print(f"뉴스 결과 없음: {query}")
            return []

        articles = []
        for entry in feed.entries[:num_results]:
            # 날짜 파싱
            published = entry.get("published", "")
            try:
                # RSS 날짜 형식 파싱
                if published:
                    dt = datetime(*entry.published_parsed[:6])
                    date_str = dt.strftime("%Y-%m-%d %H:%M")
                else:
                    date_str = ""
            except:
                date_str = published

            # 출처 추출 (제목에서 " - 출처명" 형태로 포함됨)
            title = entry.get("title", "")
            source = "Unknown"
            if " - " in title:
                parts = title.rsplit(" - ", 1)
                title = parts[0]
                source = parts[1] if len(parts) > 1 else "Unknown"

            article = {
                "title": title,
                "source": source,
                "date": date_str,
                "snippet": entry.get("summary", "")[:200],  # 요약 200자 제한
                "link": entry.get("link", "")
            }
            articles.append(article)

        return articles

    except Exception as e:
        print(f"뉴스 수집 오류 ({query}): {e}")
        return []


def get_us_market_news(num_results: int = 5) -> list:
    """미국 증시 뉴스 (S&P500, 나스닥, 다우존스)"""
    return _fetch_news_rss(
        query="US stock market S&P 500 Nasdaq Dow Jones",
        hl="en", gl="US", num_results=num_results
    )


def get_korea_market_news(num_results: int = 5) -> list:
    """한국 증시 뉴스 (코스피, 코스닥)"""
    return _fetch_news_rss(
        query="코스피 코스닥 증시",
        hl="ko", gl="KR", num_results=num_results
    )


def get_china_market_news(num_results: int = 4) -> list:
    """중국 증시 뉴스 (상해, 심천, 항셍)"""
    return _fetch_news_rss(
        query="China stock market Shanghai Hang Seng",
        hl="en", gl="US", num_results=num_results
    )


def get_europe_market_news(num_results: int = 4) -> list:
    """유럽 증시 뉴스 (FTSE, DAX, CAC)"""
    return _fetch_news_rss(
        query="Europe stock market FTSE DAX",
        hl="en", gl="US", num_results=num_results
    )


def get_global_economy_news(num_results: int = 3) -> list:
    """글로벌 경제 뉴스 (금리, 환율, 원자재)"""
    return _fetch_news_rss(
        query="Fed interest rate inflation economy",
        hl="en", gl="US", num_results=num_results
    )


def get_crypto_news(num_results: int = 3) -> list:
    """암호화폐 뉴스 (비트코인, 이더리움)"""
    return _fetch_news_rss(
        query="Bitcoin Ethereum cryptocurrency",
        hl="en", gl="US", num_results=num_results
    )


def get_custom_keyword_news(keyword: str, hl: str = "ko", gl: str = "KR", num_results: int = 5) -> list:
    """
    사용자 정의 키워드로 뉴스 검색

    Args:
        keyword: 검색할 키워드 (예: "삼성전자", "테슬라", "금리인상")
        hl: 언어 코드
        gl: 국가 코드
        num_results: 결과 개수
    """
    return _fetch_news_rss(
        query=keyword,
        hl=hl, gl=gl, num_results=num_results
    )


def format_news_for_ai(news_dict: dict) -> str:
    """
    AI 요약을 위해 뉴스를 텍스트 형식으로 변환합니다.

    Args:
        news_dict: {"market_name": [articles], ...}
    """
    if not news_dict:
        return "수집된 뉴스가 없습니다."

    formatted = []

    for market, articles in news_dict.items():
        formatted.append(f"\n{'='*20}\n## {market}\n{'='*20}")

        for i, article in enumerate(articles, 1):
            formatted.append(f"""
[{i}] {article['title']}
- 출처: {article['source']} | {article['date']}
- 내용: {article['snippet']}
""")

    return "\n".join(formatted)


def get_all_market_news() -> dict:
    """
    모든 시장의 뉴스를 수집합니다.
    """
    return {
        "🇺🇸 미국 증시": get_us_market_news(),
        "🇰🇷 한국 증시": get_korea_market_news(),
        "🇨🇳 중국 증시": get_china_market_news(),
        "🇪🇺 유럽 증시": get_europe_market_news(),
        "🌍 글로벌 경제": get_global_economy_news(),
        "₿ 암호화폐": get_crypto_news()
    }


if __name__ == "__main__":
    # 테스트
    print("=== 미국 증시 ===")
    us_news = get_us_market_news(3)
    for news in us_news:
        print(f"- {news['title']} ({news['source']})")

    print("\n=== 한국 증시 ===")
    kr_news = get_korea_market_news(3)
    for news in kr_news:
        print(f"- {news['title']} ({news['source']})")

    print("\n=== 커스텀 키워드 테스트 (삼성전자) ===")
    custom_news = get_custom_keyword_news("삼성전자", hl="ko", gl="KR", num_results=3)
    for news in custom_news:
        print(f"- {news['title']} ({news['source']})")
