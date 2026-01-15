"""
AI 뉴스 요약 모듈
Gemini API를 사용하여 뉴스를 요약하고 시장 심리를 분석합니다.
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


def summarize_news(news_text: str) -> dict:
    """
    뉴스를 요약하고 시장 심리를 분석합니다.

    Args:
        news_text: 포맷팅된 뉴스 텍스트

    Returns:
        {
            "summary": str,  # 뉴스 요약
            "sentiment": str,  # 긍정/중립/부정
            "sentiment_score": int,  # -100 ~ +100
            "key_points": list,  # 핵심 포인트
            "market_impact": str  # 시장 영향 예측
        }
    """
    model = genai.GenerativeModel('gemini-2.5-flash')

    prompt = f"""당신은 암호화폐 시장 전문 애널리스트입니다. 아래 뉴스들을 분석하여 한글로 요약해주세요.

## 수집된 뉴스:
{news_text}

## 요청 사항:
다음 형식으로 **반드시 한글로** 응답해주세요:

### 1. 오늘의 뉴스 요약 (3-5문장)
주요 뉴스를 간결하게 요약해주세요.

### 2. 핵심 포인트 (3-5개)
- 포인트 1
- 포인트 2
- 포인트 3

### 3. 시장 심리 분석
- 심리: [매우 긍정 / 긍정 / 중립 / 부정 / 매우 부정]
- 점수: [-100 ~ +100 사이 숫자]
- 근거: 심리 판단의 이유

### 4. 시장 영향 예측
향후 24-48시간 내 예상되는 시장 영향을 분석해주세요.

### 5. 투자자 액션 제안
현재 상황에서 투자자들이 고려할 만한 점을 제안해주세요.
"""

    try:
        response = model.generate_content(prompt)
        return {
            "success": True,
            "content": response.text,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    except Exception as e:
        return {
            "success": False,
            "content": f"요약 생성 실패: {str(e)}",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }


def generate_quick_summary(news_text: str) -> str:
    """
    간단한 한줄 요약을 생성합니다.
    """
    model = genai.GenerativeModel('gemini-2.5-flash')

    prompt = f"""다음 암호화폐 뉴스들을 **한 문장**으로 요약해주세요. 한글로 답변하세요.

뉴스:
{news_text}

한 문장 요약:"""

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"요약 실패: {str(e)}"


def analyze_sentiment_only(news_text: str) -> dict:
    """
    뉴스의 감성만 빠르게 분석합니다.
    """
    model = genai.GenerativeModel('gemini-2.5-flash')

    prompt = f"""다음 암호화폐 뉴스들의 시장 심리를 분석하세요.

뉴스:
{news_text}

반드시 아래 JSON 형식으로만 응답하세요:
{{"sentiment": "긍정" 또는 "중립" 또는 "부정", "score": -100에서 100 사이 정수, "reason": "한줄 이유"}}
"""

    try:
        response = model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json",
            )
        )
        import json
        return json.loads(response.text)
    except Exception as e:
        return {"sentiment": "분석실패", "score": 0, "reason": str(e)}


if __name__ == "__main__":
    # 테스트
    test_news = """
    [뉴스 1]
    제목: Bitcoin surges past $100,000 as institutional adoption grows
    출처: CoinDesk
    내용: Bitcoin has reached a new milestone...

    [뉴스 2]
    제목: SEC approves new Bitcoin ETF applications
    출처: Reuters
    내용: The Securities and Exchange Commission has approved...
    """

    print("=== 감성 분석 테스트 ===")
    sentiment = analyze_sentiment_only(test_news)
    print(sentiment)
