# Output Templates (all prose in Korean; English technical terms kept; quoted/revised manuscript text stays in the manuscript's language)

Output dir: `reviews/research-revise-YYYYMMDD-HHMM[-k]/` containing `00`–`06`, `backup/`, optional `analysis/`, `build/`, `revision_proposals.md`.

---

## 00_revision_plan.md
```
# 수정 계획
- 실행 일시 / 작업 디렉터리 / 사용한 리뷰: <dir> (선택 근거)
- 파싱된 옵션 (priority / reviewer / issues 필터, dry-run, scope, 발표 시간 [출처: 사용자/리뷰/기본값 8분])
- 리뷰 대응 확인: 리뷰 대상 파일 ↔ 현재 권위 파일 매핑, 변경 여부 (mtime/git), STALE-CHECK 이슈 목록
- 누락된 리뷰어 파일

## 1. Revision Evidence Map
### <Issue IDs> — <짧은 제목>
- Reviewer / Severity / Roadmap priority
- Original criticism (요약 + 원문 인용 위치)
- Target file / Exact location (재확인됨 여부)
- Current content: > ...
- Relevant evidence: <file:key/line> — 내용
- Criticism verdict: VALID / VALID-UNCLEAR-WRITING / INVALID / ALREADY-FIXED / UNVERIFIABLE (근거)
- Category: A–G
- Proposed correction
- Scientific risk
- Dependencies

## 2. 우선순위별 수정 계획
| Issue IDs | Priority | Target file | Location | Problem | Planned correction | Evidence | Risk |
(실행 순서대로 정렬)

## 3. 리뷰어 간 충돌과 해결
| 충돌 | 입장 A (ID) | 입장 B (ID) | 근거 | 해결 | 미해결 여부 |

## 4. 수정 대상 파일 목록 (백업 경로 포함)
## 5. 수정하지 않을 파일과 이유 (raw data, logs, prereg, 필터 밖 등)
```

## 01_changes_applied.md
```
# 적용된 수정 사항
- git 상태 (수정 전 uncommitted 파일 포함), 백업 위치
## <file>
### 변경 k — <section/slide>
- Issue IDs / Category
- Before: > ...
- After: > ...
- 과학적 근거 (증거 파일:키)
- 연쇄 수정 (다른 산출물의 대응 위치)
## 재분석 (해당 시): 스크립트 경로, 입력, 출력, 해석상 라벨 (exploratory/post-hoc)
## 삽입된 TODO 마커
```

## 02_issue_resolution_matrix.md
```
| Issue ID | Reviewer | Severity | Original problem | Correction | Status | Evidence |
Status ∈ RESOLVED / PARTIALLY RESOLVED / BLOCKED — ADDITIONAL EXPERIMENT / BLOCKED — MISSING INFORMATION / NOT APPLICABLE / DEFERRED
(모든 이슈 포함 — 필터 밖은 DEFERRED, 이유 명시)
## 상세 (P0/P1 및 RESOLVED 아닌 항목)
- Original criticism / Files modified / Exact changes / Evidence supporting resolution / Remaining limitations
## 집계
| Status | 개수 |
```

## 03_unresolved_issues.md
```
## 1. 추가 실험 필요
| ID | 필요한 실험 | 이유 | 변수 (IV/DV) | 통제 | 필요한 증거 | 현재 claim 조치 | 다음 행동 |
## 2. 누락 데이터 / 정보
## 3. 남은 confounders
## 4. 미해결 이론적 문제
## 5. Limitations (논문에 명시됨 여부)
## 6. 보류된 변경 (DEFERRED: 사용자 결정 필요한 reframing 등, 제안 원문 포함)
## 7. 미해결 리뷰어 충돌
각 항목: 다음 행동 (구체적)
```

## 04_paper_presentation_consistency.md
```
| 항목 | Paper (loc) | Slides (loc) | Script (loc) | Results source | 일치 여부 | 조치 |
항목: RQ, definitions, hypotheses, conditions, N/seeds, statistics, baselines, results, claims, limitations, conclusions
## 수치 검증 표: | 수치 | 산출물 위치 | 원천 파일:키 | 일치 |
## 남은 불일치
## 발표 시간 추정: 단어/음절 수, 추정 시간 vs 목표
```

## 05_post_revision_audit.md
```
## P0/P1 재평가
### <ID> (<reviewer lens>)
- 수정된 구간 재확인 / 증거 재확인 / 과학적으로 충분한가 / 새로운 모순 여부 / 최종 상태 (변경 시 이유)
## 6개 관점 요약 점검 (MS, PHD, PI, SP, FLS, ADV — 각 1–3줄: 원래 주요 비판이 해소되었는가)
## 수정으로 새로 생긴 문제
## 검증 결과 (PASS / FAIL / NOT PERFORMED + 이유)
> 수정 절차 완료가 과학적 타당성을 의미하지 않음.
```

## 06_revision_summary.md
```
- 검토한 이슈 수 / RESOLVED / PARTIALLY / BLOCKED (실험·정보) / DEFERRED / NOT APPLICABLE
- 수정한 파일
- 가장 중요한 과학적 수정 (Top 5)
- 남은 critical 문제
- 권장 다음 단계 (재리뷰: `/research-review` 재실행 권장 여부 포함)
```
