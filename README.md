# 글로벌 증시 뉴스 브리핑 봇

한국, 미국, 중국, 유럽 증시 뉴스를 자동으로 수집하고 AI로 요약하여 텔레그램으로 전송하는 봇입니다.

## 기능

- 🇺🇸 미국 증시 (S&P500, 나스닥, 다우존스)
- 🇰🇷 한국 증시 (코스피, 코스닥)
- 🇨🇳 중국 증시 (상해, 심천, 항셍)
- 🇪🇺 유럽 증시 (FTSE, DAX, CAC)
- 🌍 글로벌 경제 (금리, 환율, 인플레이션)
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

# 글로벌 증시 브리핑 실행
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
📰 글로벌 증시 브리핑
🕐 2024-01-15 08:00:00

### 📊 글로벌 증시 브리핑

#### 🇺🇸 미국 증시
- S&P 500이 사상 최고가를 경신하며 기술주 중심으로 상승세를 보였습니다.
- 핵심 이슈: Fed 금리 동결 기대감, AI 관련주 강세

#### 🇰🇷 한국 증시
- 코스피가 외국인 순매수에 힘입어 2% 상승했습니다.
- 핵심 이슈: 반도체 수출 호조, 원화 강세

#### 🇨🇳 중국 증시
- 상해종합지수가 정부 경기부양책 기대감에 소폭 상승했습니다.
- 핵심 이슈: 부동산 정책 완화 기대

#### 🇪🇺 유럽 증시
- DAX와 FTSE가 혼조세를 보였습니다.
- 핵심 이슈: ECB 통화정책 불확실성

### 💡 오늘의 핵심 포인트
1. 미국 기술주 강세 지속
2. 아시아 증시 외국인 매수세 유입
3. 글로벌 금리 인하 기대감 확산

### 📈 시장 심리 분석
- 전반적 심리: 낙관
- 주목할 섹터: AI/반도체 (상승), 부동산 (관망)
- 리스크 요인: 지정학적 리스크, 중국 경기 둔화

━━━━━━━━━━━━━━━━
🤖 AI 뉴스봇이 자동 생성한 요약입니다
```
