# AI 뉴스 요약 봇

암호화폐 뉴스를 자동으로 수집하고 AI로 요약하여 텔레그램으로 전송하는 봇입니다.

## 기능

- 영문/한국어 암호화폐 뉴스 자동 수집 (SerpAPI)
- Gemini AI를 활용한 뉴스 요약 및 시장 심리 분석
- 텔레그램 자동 알림
- GitHub Actions를 통한 매일 자동 실행

## 설정 방법

### 1. 필요한 API 키 발급

1. **Gemini API**: https://makersuite.google.com/app/apikey
2. **SerpAPI**: https://serpapi.com/ (월 100회 무료)
3. **텔레그램 봇**: @BotFather에서 봇 생성

### 2. 텔레그램 Chat ID 확인

```bash
# 봇에게 아무 메시지나 보낸 후 실행
python telegram_bot.py
```

### 3. 환경변수 설정

```bash
cp .env.example .env
# .env 파일을 열어 API 키 입력
```

### 4. 실행

```bash
# 의존성 설치
pip install -r requirements.txt

# 일일 브리핑 실행
python main.py briefing

# 시장 심리 체크
python main.py sentiment

# 테스트 메시지
python main.py test
```

## GitHub Actions 설정

Repository Settings > Secrets에 다음 값 추가:

- `GEMINI_API_KEY`
- `SERP_API_KEY`
- `TELEGRAM_BOT_TOKEN`
- `TELEGRAM_CHAT_ID`

## 파일 구조

```
newsBot/
├── main.py              # 메인 실행 파일
├── news_collector.py    # 뉴스 수집 모듈
├── summarizer.py        # AI 요약 모듈
├── telegram_bot.py      # 텔레그램 봇 모듈
├── requirements.txt     # 의존성
├── .env.example         # 환경변수 예시
└── .github/workflows/   # GitHub Actions
    └── daily_briefing.yml
```

## 예시 출력

```
📰 암호화폐 뉴스 브리핑
🕐 2024-01-15 08:00:00

### 1. 오늘의 뉴스 요약
비트코인이 10만 달러를 돌파하며 사상 최고가를 경신했습니다...

### 2. 핵심 포인트
- 기관 투자 확대
- ETF 승인 기대감
- 글로벌 유동성 증가

### 3. 시장 심리 분석
- 심리: 긍정
- 점수: +65
- 근거: 기관 자금 유입과 규제 완화 기대

━━━━━━━━━━━━━━━━
🤖 AI 뉴스봇이 자동 생성한 요약입니다
```
