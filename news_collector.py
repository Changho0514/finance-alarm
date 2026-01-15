"""
뉴스 수집 모듈
SerpAPI를 사용하여 글로벌 증시 뉴스를 수집합니다.
"""

import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

SERP_API_KEY = os.getenv("SERP_API_KEY")


def _fetch_news(query: str, gl: str, hl: str, num_results: int = 5) -> list:
    """
    공통 뉴스 수집 함수
    """
    url = "https://serpapi.com/search"
    params = {
        "engine": "google_news",
        "q": query,
        "gl": gl,
        "hl": hl,
        "api_key": SERP_API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        articles = []

        if "news_results" not in data:
            print(f"뉴스 결과 없음: {query}")
            return []

        for news in data["news_results"][:num_results]:
            article = {
                "title": news.get("title", ""),
                "source": news.get("source", {}).get("name", "Unknown"),
                "date": news.get("date", ""),
                "snippet": news.get("snippet", ""),
                "link": news.get("link", "")
            }
            articles.append(article)

            # 관련 스토리 추가
            for story in news.get("stories", [])[:1]:
                sub_article = {
                    "title": story.get("title", ""),
                    "source": story.get("source", {}).get("name", "Unknown"),
                    "date": story.get("date", ""),
                    "snippet": story.get("snippet", ""),
                    "link": story.get("link", "")
                }
                articles.append(sub_article)

        return articles[:num_results]

    except Exception as e:
        print(f"뉴스 수집 오류 ({query}): {e}")
        return []


def get_us_market_news(num_results: int = 5) -> list:
    """미국 증시 뉴스 (S&P500, 나스닥, 다우존스)"""
    return _fetch_news(
        query="US stock market S&P 500 Nasdaq Dow Jones",
        gl="us", hl="en", num_results=num_results
    )


def get_korea_market_news(num_results: int = 5) -> list:
    """한국 증시 뉴스 (코스피, 코스닥)"""
    return _fetch_news(
        query="코스피 코스닥 증시 주식시장",
        gl="kr", hl="ko", num_results=num_results
    )


def get_china_market_news(num_results: int = 4) -> list:
    """중국 증시 뉴스 (상해, 심천, 항셍)"""
    return _fetch_news(
        query="China stock market Shanghai Shenzhen Hang Seng",
        gl="us", hl="en", num_results=num_results
    )


def get_europe_market_news(num_results: int = 4) -> list:
    """유럽 증시 뉴스 (FTSE, DAX, CAC)"""
    return _fetch_news(
        query="Europe stock market FTSE DAX CAC Euro Stoxx",
        gl="us", hl="en", num_results=num_results
    )


def get_global_economy_news(num_results: int = 3) -> list:
    """글로벌 경제 뉴스 (금리, 환율, 원자재)"""
    return _fetch_news(
        query="global economy Fed interest rate inflation",
        gl="us", hl="en", num_results=num_results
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
        "🌍 글로벌 경제": get_global_economy_news()
    }


if __name__ == "__main__":
    # 테스트
    print("=== 미국 증시 ===")
    us_news = get_us_market_news(3)
    for news in us_news:
        print(f"- {news['title']}")

    print("\n=== 한국 증시 ===")
    kr_news = get_korea_market_news(3)
    for news in kr_news:
        print(f"- {news['title']}")
