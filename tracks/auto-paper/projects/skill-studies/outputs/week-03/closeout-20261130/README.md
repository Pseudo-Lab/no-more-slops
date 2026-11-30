# ProbeFlow 연구 종료 및 원고 공개

2026년 11월 30일 · Auto-Paper · 게시 @darkwingduck-code

ProbeFlow 연구를 종료하고 다른 프로젝트로 연구의 중심을 옮기고 있습니다. 지금까지 작성한 원고와 재사용 가능한 연구 스킬을 함께 남깁니다.

| 자료 | 내용 |
| --- | --- |
| [논문 원고 PDF](paper.pdf) | *Fixed-Pattern Block Continuation for Exact Integer Determinants*. 2026년 11월 28일자 21쪽 익명 검토본 |
| [LaTeX 원고 ZIP](manuscript-latex.zip) | 같은 판본의 편집 가능한 원문·그림·참고문헌 |
| [ProbeFlow SKILL.md](../../../../../skills/probeflow-evidence-acquisition/SKILL.md) | 비용과 공개 범위가 정해진 관측에서 다음 증거 획득 또는 중단을 선택하는 기존 연구 스킬 |

## 원고와 후속 결과

원고는 희소 정수 행렬식 계산에서 스칼라 피벗이 0일 때, 원래 소거 계획의 희소 패턴을 유지하며 2×2 블록으로 이어갈 수 있는 조건을 정리합니다. 같은 물리 장비에서 수행한 비교이며, 속도 결과의 적용 범위는 원고에 명시했습니다. 이 판본은 저널에 접수하지 않은 작업 원고입니다.

원고 이후 실험에서도 기존 두 행렬에서 유리한 결과가 남았습니다. 새 표본에서는 블록 보정 덕분에 여러 대조군을 동시에 앞서는 전체 실행 시간 우위를 확인하지 못했습니다. 추가 장비 검증과 속도 우위를 내세운 투고는 진행하지 않았습니다. 이 결과는 원고 작성 이후의 기록으로 남깁니다.

스킬은 ProbeFlow 초기의 증거 획득 설계를 재사용하기 위한 참고 자료입니다. 행렬식 계산 구현과 전체 벤치마크 자료는 이 게시에 포함되어 있지 않습니다.

## 감사의 말

This work was created as part of the No-More-Slops group activities at Pseudo Lab.
