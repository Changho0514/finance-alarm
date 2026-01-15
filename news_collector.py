"""
뉴스 수집 모듈
SerpAPI를 사용하여 다양한 소스에서 뉴스를 수집합니다.
"""

import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

SERP_API_KEY = os.getenv("SERP_API_KEY")


def get_crypto_news(query: str = "Bitcoin cryptocurrency", num_results: int = 10) -> list:
    """
    암호화폐 관련 뉴스를 수집합니다.

    Args:
        query: 검색 키워드
        num_results: 가져올 뉴스 개수

    Returns:
        뉴스 기사 리스트 [{"title": str, "source": str, "date": str, "snippet": str, "link": str}]
    """
    url = "https://serpapi.com/search"
    params = {
        "engine": "google_news",
        "q": query,
        "gl": "us",
        "hl": "en",
        "api_key": SERP_API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        articles = []

        if "news_results" not in data:
            print(f"뉴스 결과 없음: {data.get('error', 'Unknown error')}")
            return []

        for news in data["news_results"][:num_results]:
            # 메인 뉴스
            article = {
                "title": news.get("title", ""),
                "source": news.get("source", {}).get("name", "Unknown"),
                "date": news.get("date", ""),
                "snippet": news.get("snippet", ""),
                "link": news.get("link", "")
            }
            articles.append(article)

            # 관련 스토리가 있으면 추가
            for story in news.get("stories", [])[:2]:
                sub_article = {
                    "title": story.get("title", ""),
                    "source": story.get("source", {}).get("name", "Unknown"),
                    "date": story.get("date", ""),
                    "snippet": story.get("snippet", ""),
                    "link": story.get("link", "")
                }
                articles.append(sub_article)

        return articles[:num_results]

    except requests.exceptions.RequestException as e:
        print(f"뉴스 수집 오류: {e}")
        return []
    except Exception as e:
        print(f"예상치 못한 오류: {e}")
        return []


def get_korean_crypto_news(num_results: int = 5) -> list:
    """
    한국어 암호화폐 뉴스를 수집합니다.
    """
    url = "https://serpapi.com/search"
    params = {
        "engine": "google_news",
        "q": "비트코인 암호화폐",
        "gl": "kr",
        "hl": "ko",
        "api_key": SERP_API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        articles = []

        if "news_results" not in data:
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

        return articles

    except Exception as e:
        print(f"한국 뉴스 수집 오류: {e}")
        return []


def format_news_for_ai(articles: list) -> str:
    """
    AI 요약을 위해 뉴스를 텍스트 형식으로 변환합니다.
    """
    if not articles:
        return "수집된 뉴스가 없습니다."

    formatted = []
    for i, article in enumerate(articles, 1):
        formatted.append(f"""
[뉴스 {i}]
제목: {article['title']}
출처: {article['source']}
날짜: {article['date']}
내용: {article['snippet']}
""")

    return "\n".join(formatted)


if __name__ == "__main__":
    # 테스트
    print("=== 영문 뉴스 ===")
    en_news = get_crypto_news()
    for news in en_news[:3]:
        print(f"- {news['title']}")

    print("\n=== 한국 뉴스 ===")
    kr_news = get_korean_crypto_news()
    for news in kr_news[:3]:
        print(f"- {news['title']}")
