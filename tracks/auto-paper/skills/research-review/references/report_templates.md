# Report Templates

All prose in Korean; English technical terms kept. Replacement text in the
language of the target artifact. Every location must exist in
`00_artifact_inventory.md`. Every substantive issue carries an evidence tag:
**[Confirmed]** / **[Plausible]** / **[Unverified]**.

Universal trace rule for every Critical/Major issue:
**WHERE -> WHY it matters -> WHO challenges it -> WHAT evidence is missing -> HOW to correct -> WHAT uncertainty remains.**

---

## 00_artifact_inventory.md

```
# 연구 산출물 인벤토리
- 검토 일시 / 작업 디렉터리 / 파싱된 옵션 (리뷰어, focus, 발표 시간 [가정 여부], 출력 경로)

## 1. 산출물 목록
| # | 경로 | 유형 | 식별 버전 (근거) | 관련 섹션 | 접근성 | 다른 산출물과의 관계 |

## 2. 권위 버전 판단
- 선택한 파일과 근거, 대안 후보

## 3. Fact Sheet (판단 없음, 사실 + 위치만)
- Research questions (원문 + 위치)
- Hypotheses (원문 + 위치, confirmatory / exploratory)
- Preregistration 여부 및 위치
- 조건 / baselines / metrics / N, seeds / 통계 절차
- 핵심 수치 (값, 출처 파일·키, 논문/슬라이드 내 위치)
- 저자가 명시한 limitations

## 4. 접근 불가 또는 제한된 산출물
| 경로 | 제한 내용 | 리뷰에 미치는 영향 |

## 5. 제외한 경로 (데이터셋, 캐시, 비밀정보 등)
```

---

## 01–06 Reviewer report

```
# <리뷰어 이름> 리뷰 — <프로젝트 식별명>
> 관점: <lens>. 핵심 질문: "<core question>"

## A. 종합 평가 (Overall Assessment)
- 전반적 과학적 품질 / 주요 강점 / 주요 약점 / 과학적 방어 가능성 / 발표 품질
- (FLS only) ### Mandatory Fundamental Criticism — 6 items
- (ADV only) ### Simulated Negative Review + ### Rejection-point triage table
  | Point | 분류 (Valid / Writing misunderstanding / Answerable with existing evidence / Reanalysis / Experiment / Narrower claim) | 근거 |

## B. 논문 피드백 (Paper-Specific)
### <ID> — <짧은 제목>  [Confirmed|Plausible|Unverified]
- **Severity:** Critical / Major / Moderate / Minor
- **Location:** `file — section/page/line`
- **Original statement:** > quote (if appropriate)
- **Problem:**
- **Reviewer criticism:** (이 리뷰어가 실제로 할 말)
- **Scientific consequence:**
- **Required correction:** (구체적으로)
- **Proposed revision:** (replacement text)
- **Missing evidence:**
- **Remedy:** Writing / Reanalysis / Experiment / Claim reduction / Conceptual reframing / Limitation
- **Residual uncertainty:**

## C. 발표 피드백 (Presentation-Specific)
(발표 시간: N분 [가정/사용자 지정])
### <ID-S##> — Slide <n>
- **Problem:** / **Likely reviewer reaction:** / **Slide correction:** / **Script correction:** (spoken text) / **Supporting evidence:** / **Backup slide:** Required|Recommended|Unnecessary / **Priority:**
- Pacing assessment: slides vs minutes, sections that overrun, what to cut.
- Can the audience follow without having read the paper?

## D. 예상 질문과 답변
### <ID-Q##> "<exact question>"
1. 질문 이유 2. 현재 증거 3. 가장 방어 가능한 답변 (oral length) 4. 근거 산출물 5. 부족한 증거 6. 준비 사항 7. 난이도 (High/Med/Low)

## E. 필수 수정 사항
- Non-negotiable scientific corrections: (ID, target file:location)
- Important improvements:
- Optional improvements:

## F. 리뷰어 판정
- **Verdict:** Defensible with current evidence | Minor revision needed | Major revision needed | Central conclusion not yet defensible | Insufficient evidence to assess
- 가장 심각한 우려 3가지
- 단일 최고 가치 수정
- 남은 불확실성
- 이 수준에서 방어 가능해지기 위한 조건
> 시뮬레이션된 판정이며 실제 특정 리뷰어의 결정을 예측하지 않음.
```

---

## 07_scientific_audit.md

```
# 과학적 감사
## A. Unclear Statements
| Loc | Original | 왜 불명확한가 | 가능한 해석 | 의도된 의미 (근거 있을 때만) | 누락된 설명 | 분류 (writing/missing info/scientific uncertainty/unsupported/conceptual confusion) | Replacement |
## B. Claim–Evidence Alignment
| Claim (원문, 위치) | 근거 | 직접 측정 여부 | 증거 강도 | 대안 설명 | 판정 (Supported/Partially/Unsupported/Contradicted/Not assessable) | Causal? | 수정 |
## C. Experimental Validity
(항목별 점검표) + **Weakest link:** ...
## D. Alternative Explanations
### Finding k — competitors, supporting/contradicting evidence, discriminating experiment, causal claim justified?
## E. Novelty & Literature
| Contribution | 분류 | 가장 가까운 선행연구 (검색으로 확인된 것만, 링크) | 검증 상태 |
## F. Paper–Presentation–Script Consistency
| 유형 | Paper loc | Slide/Script loc | 불일치 내용 | 수정 |
## G. Preregistration & Integrity
(없으면 "Preregistration 문서 없음 — 감사 생략" 및 영향)
```

---

## 08_cross_reviewer_synthesis.md

```
## A. Reviewer Comparison Matrix
| Dimension | MS | PHD | PI | SP | FLS | ADV |   (qualitative: 강함/보통/약함/평가불가 + 한 줄 근거)
Dimensions: Clarity, Methodology, Experimental validity, Statistical evidence, Conceptual coherence, Novelty, Scientific significance, Reproducibility, Presentation quality
+ 평가 차이에 대한 설명
## B. Consensus Criticisms
| Issue | Reviewers (IDs) | Evidence | Severity | Correction |   (합의 ≠ 증명)
## C. Reviewer-Specific Concerns  (특히 SP / FLS)
## D. Conflicting Recommendations
각 입장 / 전제 / 관련 증거 / tradeoff / 권장 해결 (불확실하면 그대로 남김)
```

---

## 09_revision_roadmap.md

```
P0 Critical — central conclusion at risk | P1 Major | P2 Moderate | P3 Minor
| Priority | Issue ID | Reviewers | File/location | Problem | Exact correction | Remedy type | Expected benefit |
Remedy types: Writing-only revision, Reanalysis, Additional experiment, Additional control, Claim reduction, Conceptual reframing, Explicit limitation, Slide revision, Script revision

## Buckets
1. 발표 전 필수 2. 제출 전 필수 3. 권장 4. 선택 5. 향후 연구
## 실험 없이 해결 가능한 항목
## 방어 가능해지기 위한 최소 수정 세트 (minimum defensible revision)
```

---

## 10_predicted_qa.md

```
## Top 20
### Q1. "<question>"
- Reviewer level / Likelihood / Scientific importance / Difficulty
- Best defensible answer (oral, 2–5 sentences; 증거 부족 시 "현재 알 수 없음"을 명시)
- Supporting evidence / Missing evidence / Preparation / Backup slide
Coverage: motivation, RQ, hypothesis, theory, design, controls, statistics, interpretation, novelty, alternatives, limitations, generalizability, significance.
## 기타 고유 질문 (각 리뷰어 리포트 참조 ID)
```

---

## 11_executive_summary.md

```
- 전반적 과학적 방어 가능성
- 가장 심각한 약점
- Top 5 수정 사항 (ID, 위치, remedy)
- 가장 근본적인 과학적 반론
- 가장 중요한 누락 실험 또는 분석
- 가장 강하게 방어 가능한 기여
- 발표 준비도 / 제출 준비도
- 6명 리뷰어 판정 표, Critical/Major 개수
- 권장 다음 단계
> 모든 판정은 시뮬레이션이며 실제 리뷰 결과의 예측이 아님.
```
