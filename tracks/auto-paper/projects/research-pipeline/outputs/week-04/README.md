# Week 04 결과물

- 작성자: @chewonc (조채원, Oregon State University)
- 트랙: Auto-Paper
- 결과물: [발표 자료 PPTX](presentation.pptx)
- 발표: 5회차 세션 ([영상 50:48부터](https://www.youtube.com/watch?v=7B_Nh49Y1fM&t=3048s))
- 상태: 발표 완료. 논문 원고와 실험 코드는 이 저장소에 포함되어 있지 않습니다.

## 주제

Test-Set Epoch Selection Inflates a Lightweight Failure Attributor: An Audit of StepFinder on Who&When
(Who&When 멀티에이전트 실패 원인 추적 — Epoch 선택이 성능을 부풀릴 수 있다)

## 요약

- 과제: Who&When (ICML 2025) 실패 trace 184개(AG 126, HC 58)에서 책임 에이전트와 결정적 단계 찾기. 지표: step accuracy.
- 재현 대상: StepFinder (KDD 2026) — 코드·학습 데이터가 공개된 경량 방법 중 최고 성능.
- 처음 목표(0.6B 모델 인과 특성으로 경량 범주 SOTA)에서, 재현 중 발견한 문제로 평가 감사 논문으로 전환.
- 발견 1: 공식 코드는 test 정확도로 epoch를 선택. validation 기반 clean 프로토콜에서 AG 29.63 → 22.38 (−7.3%p, p = 0.004), HC 22.99 → 11.72 (−11.3%p, p = 0.033). 시드 5개.
- 학습–평가 중복(AG 질문 7개, HC trace 3개)도 있었지만 영향은 최대 +2.7%p로, 점수를 크게 바꾼 것은 epoch 선택.
- 발견 2: Qwen3-0.6B 인과 특성(surprisal, attention/ablation influence) 효과가 학습 데이터에 따라 엇갈림 (합성 trace HC 11.72 → 17.59, 실제 trace 5-fold CV 4.83 → 12.07 등).
- 발견 3: 합성 학습 trace에서는 실제 trace에서 통하던 인과 신호가 사라짐 (AG attention influence top-1: 실제 31.7% vs 합성 4.5%).
- 에이전트 단위 정확도도 같은 양상: clean 기준 AG는 '가장 많이 말한 에이전트' 기준선(42.86)과 비슷한 42.38.

## 재현 및 검증

- 수치는 작성자의 실험 보고입니다. 이번 제출에서 다시 실행하지 않았습니다.
- 미확인 범위: StepFinder 한 방법만 감사 (MASPrism은 코드 비공개, AgenTracer 확인 불가). test set이 작음(HC trace 1개 = 1.7%p). CV 학습셋 HC 약 46개, Who&When Pro는 분포가 test와 다름.

## 추가 결과물: SaveBell (Meta Global AI Developer Hackathon)

같은 주에 hackathon-idea-strategist 스킬([PR #38](https://github.com/Pseudo-Lab/no-more-slops/pull/38))로 기획해 해커톤에 낸 작업입니다. Auto-Application 성격의 결과물이라 여기에는 링크만 둡니다.

- 저장소: https://github.com/chewonc/save-bell (Apache 2.0)
- 서비스: https://save-bell.vercel.app (로그인 없는 데모: https://save-bell.vercel.app/demo)
- 내용: 새로 공개된 보안 권고가 연결한 GitHub 저장소에 실제로 해당하는지 조건별로 판정하고, 해당하면 승인 뒤 draft PR로 수정안을 엽니다.
- PR #38 제출 당시에는 해커톤 채점 중 API 한도 문제로 비공개였고, 지금은 공개 상태입니다.

## 지표와 레슨런

- 제언: ① validation 기반 모델 선택 결과 보고 ② 여러 학습 데이터 출처에서 검증 ③ 뒤 단계가 실제로 오류에 반응하는 학습 데이터 사용.
