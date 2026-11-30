# 청약비서 (Apartment Alert)

- 작성자: @Woo-Yeol
- 트랙: Auto-Application
- 서비스: 공개 주소 없음. Mac mini 한 대에서 상시 구동하는 1인용 개인 비서(NestJS + React, pm2).
- 소스 코드: 비공개 저장소(Woo-Yeol/apartment-alert). 이 폴더에는 서비스 소개, 리뷰 기록만 둡니다.

## 무엇을 하나

청약홈을 매일 들여다보지 않아도, 내 기준에 맞는 청약 공고가 뜨면 **"무엇을, 언제까지, 어떻게"** 할지 알려 주는 개인 청약 모니터링 비서입니다.

- 청약홈 공공 API(APT 분양 · 무순위/잔여세대 · 임의공급)를 하루 3회 수집합니다.
- 코드 수정 없이 바꿀 수 있는 JSON 규칙(`all`/`any`/`not` × 12개 연산자)으로 거르고, 조건마다 통과·탈락 이유를 남깁니다.
- 주택형별 분양가·전용면적 조건을 지원하고, 같은 주택형이 여러 조건을 함께 충족해야 매칭됩니다.
- 주변 유사 면적(±3㎡) 최근 6개월 실거래 중위값과의 차이를 참고값으로 보여 줍니다. 표본이 5건 미만이면 숨깁니다.
- 매칭되면 텔레그램으로 알리고, 접수일에서 거꾸로 계산한 기한이 붙은 체크리스트(공고문 정독 → 예치금 확인 → 접수 → 발표 확인)를 만듭니다.
- 청약 자동 신청과 당첨 확률 예측은 일부러 뺐습니다(본인인증·법적 위험).

```mermaid
flowchart LR
    API["청약홈 공공 API<br/>APT · 무순위 · 임의공급"] -->|"하루 3회"| C["수집기<br/>공고번호 기준 upsert"]
    C --> DB["SQLite<br/>공고 · 주택형 · 실거래"]
    DB --> F["규칙 엔진<br/>조건별 통과·탈락 이유"]
    F --> N["알림<br/>텔레그램 + 기한 체크리스트"]
    F --> W["대시보드<br/>D-day · 주택형 시세갭"]
```

## 스택

NestJS 11 · TypeScript · better-sqlite3(WAL) · React 19 + Vite + TanStack Query · Vitest · pm2. 실거래 비교는 국토교통부 실거래가 API.

## 이 프로젝트에서 쓴 도구

| 도구 | 쓴 곳 |
| --- | --- |
| Hermes Agent | 8주차 리뷰 대상 선정, 운영 DB 읽기 전용 확인, 문서 갱신 초안, 고도화 계획 |
| Claude Code | 리뷰 수치 재확인, 테스트 실행, 발표 자료, 이 제출물 |

이 저장소의 스킬은 새로 추가하지 않았습니다.

## 결과물

- [Week 08](outputs/week-08/README.md): 서비스 리뷰. 실제로 확인된 것과 아직 가설인 것을 나눔

> This work was created as part of the No-More-Slops group activities at Pseudo Lab.
