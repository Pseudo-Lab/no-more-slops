# research-pipeline

Auto-Paper 트랙의 [chewonc](https://github.com/chewonc) 기여입니다. 기여 PR: [#1](https://github.com/Pseudo-Lab/no-more-slops/pull/1), [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12).

## 주차별 결과물

주차 번호는 발표한 세션 회차에서 1을 뺀 값입니다 (1주차 결과물을 2회차 세션에서 발표).

| 주차 | 주제 | 결과물 | 발표 |
| --- | --- | --- | --- |
| [week-01](outputs/week-01/README.md) | TestCase-Eval: AI가 테스트 입력 대신 입력을 만드는 프로그램을 쓰게 하면? | [PPTX](outputs/week-01/presentation.pptx) | 2회차 |
| [week-02](outputs/week-02/README.md) | 학습 없는 Δμ 점수로 제품 이미지 이상 탐지 | [PPTX](outputs/week-02/presentation.pptx) | 3회차 |
| [week-03](outputs/week-03/README.md) | Liar's Bar 담합 탐지 중간 보고 | [PPTX](outputs/week-03/presentation.pptx) | 4회차 |
| [week-04](outputs/week-04/README.md) | Who&When 실패 원인 추적: StepFinder 재현 감사 | [PPTX](outputs/week-04/presentation.pptx) | 5회차 |
| [week-06](outputs/week-06/README.md) | MEDEC 진료 기록 오류 탐지: 역할 흐름 LoRA와 시험 문제 정답 공개 문제 | [PPTX](outputs/week-06/presentation.pptx) | 7회차 |

week-05는 6회차 세션에 참석하지 못해 결과물이 없습니다.

## 재사용 스킬

| 스킬 | 적용 범위 |
| --- | --- |
| [benchmark-finder](../../skills/benchmark-finder/SKILL.md) | 벤치마크·데이터셋 탐색과 벤치마크 중심 선행연구 기록 |
| [compute-planner](../../skills/compute-planner/SKILL.md) | 사용자의 시간·경험·하드웨어에 따른 연구 계산 비용과 수행 가능성 판단 |
| [experiment-runner](../../skills/experiment-runner/SKILL.md) | 사전에 고정한 단일 논문의 실험 계획 실행과 결과 저장 |
| [paper-results-reviser](../../skills/paper-results-reviser/SKILL.md) | 완료된 결과에 맞춰 기존 논문 주장과 원고 수정 |
| [paper-to-latex](../../skills/paper-to-latex/SKILL.md) | 기존 원고를 내용 보존하여 LaTeX·Overleaf 프로젝트로 변환 |
| [paper-visuals](../../skills/paper-visuals/SKILL.md) | 기존 원고와 근거에 맞춘 재현 가능한 표·그림 제작 |
| [paper-writer](../../skills/paper-writer/SKILL.md) | 단일 연구 계획의 실험 전·후 전체 원고 작성 |
| [prior-work-checker](../../skills/prior-work-checker/SKILL.md) | 벤치마크 기반 연구 질문의 선행연구 중복·신규성 확인 |
| [research-benchmark-advisor](../../skills/research-benchmark-advisor/SKILL.md) | 실시간 웹 근거로 4일 안에 공개 SOTA 기준선을 넘을 가능성이 높은 하위 분야·벤치마크 조합 조사와 순위화 (단독 사용) |
| [research-pipeline](../../skills/research-pipeline/SKILL.md) | 연구 질문, 벤치마크, 선행연구, 수행 가능성과 계획을 연결하는 연구 기획 조정 |
| [research-planner](../../skills/research-planner/SKILL.md) | 벤치마크 기반 질문을 실행 가능한 연구 계획으로 구체화 |
| [research-question-parser](../../skills/research-question-parser/SKILL.md) | 파일과 노트에서 연구 질문·아이디어 추출 |
| [research-readiness-advisor](../../skills/research-readiness-advisor/SKILL.md) | 사용자 조건과 논문 완성 가능성을 기준으로 연구 후보 검토 |

#1과 #12는 기초 연구 기획 스킬 7개의 최신 본문과 참조 자료를 함께 제공합니다. `experiment-runner`, `paper-results-reviser`, `paper-to-latex`, `paper-visuals`, `paper-writer`, `research-benchmark-advisor`는 #12에 포함된 확장 스킬이며, 위 표는 해당 제출 브랜치의 원본으로 연결합니다.

같은 이름의 스킬을 주차별로 복사하지 않고 `tracks/auto-paper/skills/`의 기존 스킬을 개선합니다. 비슷한 스킬은 위 입력·역할 범위를 기준으로 선택합니다.

## PR 관계

기초 연구 기획은 [#1](https://github.com/Pseudo-Lab/no-more-slops/pull/1), 실험·집필·변환 확장과 기획 개선은 [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12)에서 시작했습니다. #12가 #1에서 분기된 이력은 유지합니다.

[공통 규칙 #16](https://github.com/Pseudo-Lab/no-more-slops/pull/16)을 먼저 반영한 뒤에는 #1과 #12를 어느 순서로 병합해도 됩니다. 두 PR의 공유 파일은 #12의 최신 기획 개선 내용을 기준으로 동일하게 맞췄고, #1의 별도 기여 기록과 #12의 확장 스킬은 각 PR에 남겼습니다. 같은 스킬을 다른 이름으로 복제하지 않습니다.
