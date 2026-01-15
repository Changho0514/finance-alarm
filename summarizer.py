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
    글로벌 증시 뉴스를 요약하고 시장 심리를 분석합니다.

    Args:
        news_text: 포맷팅된 뉴스 텍스트

    Returns:
        {
            "success": bool,
            "content": str,  # 분석 결과
            "timestamp": str
        }
    """
    model = genai.GenerativeModel('gemini-2.5-flash')

    prompt = f"""당신은 글로벌 증시 전문 애널리스트입니다. 아래 각 지역별 증시 뉴스를 분석하여 한글로 요약해주세요.

## 수집된 뉴스:
{news_text}

## 요청 사항:
다음 형식으로 **반드시 한글로** 응답해주세요:

### 📊 글로벌 증시 브리핑

#### 🇺🇸 미국 증시
- 주요 동향 (2-3문장)
- 핵심 이슈

#### 🇰🇷 한국 증시
- 주요 동향 (2-3문장)
- 핵심 이슈

#### 🇨🇳 중국 증시
- 주요 동향 (2-3문장)
- 핵심 이슈

#### 🇪🇺 유럽 증시
- 주요 동향 (2-3문장)
- 핵심 이슈

### 💡 오늘의 핵심 포인트
1. 포인트 1
2. 포인트 2
3. 포인트 3

### 📈 시장 심리 분석
- 전반적 심리: [매우 낙관 / 낙관 / 중립 / 비관 / 매우 비관]
- 주목할 섹터: 상승/하락 예상 섹터
- 리스크 요인: 주의해야 할 점

### 🎯 투자자 체크포인트
오늘 투자자들이 주목해야 할 핵심 사항을 3가지로 정리해주세요.

### 🏆 오늘의 추천 주식 TOP 5
오늘 뉴스 분석을 기반으로 주목할 만한 주식 5개를 추천해주세요.
각 종목에 대해 다음 형식으로 작성:

1. **종목명 (티커)** - 국가
   - 추천 이유: (뉴스 기반 구체적 이유)
   - 관련 섹터: 

2. **종목명 (티커)** - 국가
   - 추천 이유:
   - 관련 섹터:

3. **종목명 (티커)** - 국가
   - 추천 이유:
   - 관련 섹터:

4. **종목명 (티커)** - 국가
   - 추천 이유:
   - 관련 섹터:

5. **종목명 (티커)** - 국가
   - 추천 이유:
   - 관련 섹터:

⚠️ 투자 유의사항: 위 추천은 뉴스 분석 기반이며, 투자 결정 전 추가적인 분석이 필요합니다.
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

    prompt = f"""다음 글로벌 증시 뉴스들을 **한 문장**으로 요약해주세요. 한글로 답변하세요.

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
    글로벌 증시 뉴스의 시장 심리를 빠르게 분석합니다.
    """
    model = genai.GenerativeModel('gemini-2.5-flash')

    prompt = f"""다음 글로벌 증시 뉴스들의 시장 심리를 분석하세요.

뉴스:
{news_text}

반드시 아래 JSON 형식으로만 응답하세요:
{{"sentiment": "낙관" 또는 "중립" 또는 "비관", "score": -100에서 100 사이 정수, "us": "미국 한줄평", "kr": "한국 한줄평", "reason": "전반적 판단 이유"}}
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
    제목: S&P 500 hits new record high as tech stocks surge
    출처: Reuters
    내용: The S&P 500 reached a new all-time high...

    [뉴스 2]
    제목: 코스피, 외국인 매수세에 2% 상승
    출처: 한국경제
    내용: 코스피 지수가 외국인 투자자들의 순매수에...
    """

    print("=== 감성 분석 테스트 ===")
    sentiment = analyze_sentiment_only(test_news)
    print(sentiment)
