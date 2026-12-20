# 스킬 역할 안내

[ProbeFlow evidence acquisition](../tracks/auto-paper/skills/probeflow-evidence-acquisition/SKILL.md): 고정된 도구·관측 권한·비용·예산에서 다음 정보 획득 한 번 또는 STOP/ABSTAIN을 선택하는 연구 참고 후보입니다. 기존 v14 공개 스킬을 [Auto-Paper Week 03](../tracks/auto-paper/projects/skill-studies/outputs/week-03/README.md)에서 이어갑니다.

새 스킬을 만들기 전에 같은 입력·목적·출력을 담당하는 스킬과 열린 PR을 확인합니다. 아래 목록은 최초 정리 PR들의 등록 대상입니다. 링크 대상은 해당 PR이 병합되면 기본 브랜치에 나타납니다. 현재 체크아웃의 실제 목록은 `python3 scripts/check_repository.py --catalog`로 확인합니다. 새 스킬을 추가하거나 범위를 바꿀 때 이 안내도 갱신합니다.

`research-pipeline`은 #1에서 시작해 #12에서 개선되었습니다. 병합 순서에 따라 내용이 달라지지 않도록 공통 개선본을 두 PR에 동일하게 반영합니다. 별도 연구 지침인 #11은 `evidence-tracked-research`로 이름을 구분했습니다. 같은 분야를 다루는 스킬도 입력 형식·단계·검증 목적이 다르면 유지하며, 사용자가 어느 것을 선택할지 위 기준으로 설명합니다.

## Auto-Paper

| 스킬 | 적용 범위 | 최초 정리 PR |
| --- | --- | --- |
| [audit-paper-citations](../tracks/auto-paper/skills/audit-paper-citations/SKILL.md) | 인용 문장·참고문헌과 원문의 부합성을 검사합니다. | [#4](https://github.com/Pseudo-Lab/no-more-slops/pull/4) |
| [benchmark-finder](../tracks/auto-paper/skills/benchmark-finder/SKILL.md) | 연구 질문에 맞는 공개 벤치마크와 평가 기준을 찾습니다. | [#1](https://github.com/Pseudo-Lab/no-more-slops/pull/1) · [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [compute-planner](../tracks/auto-paper/skills/compute-planner/SKILL.md) | 사용 가능한 계산 자원과 기간 안에서 실험 가능성을 판단합니다. | [#1](https://github.com/Pseudo-Lab/no-more-slops/pull/1) · [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [draft-conference-paper](../tracks/auto-paper/skills/draft-conference-paper/SKILL.md) | 실험 전 학회 논문의 Abstract·Introduction·Related Work를 작성합니다. | [#4](https://github.com/Pseudo-Lab/no-more-slops/pull/4) |
| [evidence-driven-paper](../tracks/auto-paper/skills/evidence-driven-paper/SKILL.md) | 공정한 비교·기여 귀속·근거 중심 집필과 쌍별 결과 검증 하네스를 제공합니다. | [#6](https://github.com/Pseudo-Lab/no-more-slops/pull/6) |
| [evidence-tracked-research](../tracks/auto-paper/skills/evidence-tracked-research/SKILL.md) | 출처·비용·독립 주장 검토·스킬 개선 근거를 관리하는 연구 지침. 연구 계획 조합과 구분합니다. | [#11](https://github.com/Pseudo-Lab/no-more-slops/pull/11) |
| [experiment-report-to-paper](../tracks/auto-paper/skills/experiment-report-to-paper/SKILL.md) | 완료된 실험 Markdown 보고서를 학회 형식 Word 논문으로 작성합니다. | [#4](https://github.com/Pseudo-Lab/no-more-slops/pull/4) |
| [experiment-runner](../tracks/auto-paper/skills/experiment-runner/SKILL.md) | 확정한 계획에 따라 대조군을 갖춘 실험 실행을 지원합니다. | [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [experiment-to-paper](../tracks/auto-paper/skills/experiment-to-paper/SKILL.md) | 저장된 JSON 실험 결과를 근거 표로 내보내고 원고를 작성합니다. | [#8](https://github.com/Pseudo-Lab/no-more-slops/pull/8) |
| [llm-api-experiment-runs](../tracks/auto-paper/skills/llm-api-experiment-runs/SKILL.md) | 유료 LLM·검증기 API 실험의 사전 점검·비용 추정·재개 가능한 기록·실패 처리·완료 검사를 다룹니다. | [#21](https://github.com/Pseudo-Lab/no-more-slops/pull/21) |
| [paper-code-audit](../tracks/auto-paper/skills/paper-code-audit/SKILL.md) | 논문의 방법·설정·수치를 코드·데이터·실행 기록과 대조하고 다시 계산합니다. 결과로 원고를 고치는 `paper-results-reviser`와 달리 구현과의 불일치를 찾습니다. | [#21](https://github.com/Pseudo-Lab/no-more-slops/pull/21) |
| [paper-readability-pass](../tracks/auto-paper/skills/paper-readability-pass/SKILL.md) | 빌드된 짧은 논문 PDF의 가독성을 회차마다 점검합니다. 채택 논문 구조 비교, 원고만 읽는 새 리뷰어, 글·캡션만 고치는 수정, 쪽 이미지 확인을 반복합니다. 숫자·결과 대조와 형식 검사는 하지 않습니다. | [#22](https://github.com/Pseudo-Lab/no-more-slops/pull/22) |
| [paper-results-reviser](../tracks/auto-paper/skills/paper-results-reviser/SKILL.md) | 완료된 실험 결과와 원고의 주장·수치를 대조하고 수정합니다. | [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [human-judge-check](../tracks/auto-paper/skills/human-judge-check/SKILL.md) | LLM 판정 라벨 일부를 사람이 가린 화면에서 다시 판정하게 하고, 일치율과 κ를 라벨별·층별로 냅니다. | [#33](https://github.com/Pseudo-Lab/no-more-slops/pull/33) |
| [mock-review-panel](../tracks/auto-paper/skills/mock-review-panel/SKILL.md) | 관점이 다른 새 리뷰어 3명에게 원고를 따로 심사받아 구체적 지적을 모읍니다. 점수로 채택을 예측하지 않고, 리뷰어 정확도를 채택·미채택 논문으로 보정하는 절차를 포함합니다. | [#33](https://github.com/Pseudo-Lab/no-more-slops/pull/33) |
| [paper-review-local](../tracks/auto-paper/skills/paper-review-local/SKILL.md) | 로컬 원고·인용 키·그림·PDF 및 텍스트 중복을 검사합니다. | [#8](https://github.com/Pseudo-Lab/no-more-slops/pull/8) |
| [paper-to-latex](../tracks/auto-paper/skills/paper-to-latex/SKILL.md) | 원고를 LaTeX 프로젝트로 변환하고 내용·빌드 결과를 검사합니다. | [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [paper-visuals](../tracks/auto-paper/skills/paper-visuals/SKILL.md) | 논문에 필요한 도표와 시각 자료를 구성합니다. | [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [paper-writer](../tracks/auto-paper/skills/paper-writer/SKILL.md) | 하나의 연구 프로젝트를 실험 전·후 원고로 구성합니다. | [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [prescreen-calibration](../tracks/auto-paper/skills/prescreen-calibration/SKILL.md) | 주제 사전 점검표가 실제 채택 논문까지 떨어뜨리는지, 본회의와 Findings를 가르는지 채택 논문 표본으로 확인하고 수정안을 냅니다. | [#33](https://github.com/Pseudo-Lab/no-more-slops/pull/33) |
| [prior-work-checker](../tracks/auto-paper/skills/prior-work-checker/SKILL.md) | 기존 연구와의 중복·참신성·SOTA 비교 조건을 확인합니다. | [#1](https://github.com/Pseudo-Lab/no-more-slops/pull/1) · [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [research-benchmark-advisor](../tracks/auto-paper/skills/research-benchmark-advisor/SKILL.md) | 실시간 웹 근거로 하위 분야·공개 벤치마크·SOTA 방법을 조사해, 초보 연구자가 4일 안에 가장 강한 공개 기준선을 넘을 가능성이 높은 조합을 순위로 제시합니다. 다른 스킬 없이 단독으로 사용합니다. | [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [research-pipeline](../tracks/auto-paper/skills/research-pipeline/SKILL.md) | 연구 질문·벤치마크·선행연구·계산 예산을 연결하는 연구 흐름 조합. #12에서 실험·집필 단계로 확장합니다. | [#1](https://github.com/Pseudo-Lab/no-more-slops/pull/1) · [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [research-planner](../tracks/auto-paper/skills/research-planner/SKILL.md) | 질문을 비교 기준과 실행 가능한 연구 계획으로 구체화합니다. | [#1](https://github.com/Pseudo-Lab/no-more-slops/pull/1) · [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [research-question-parser](../tracks/auto-paper/skills/research-question-parser/SKILL.md) | 문서에서 연구 질문과 검증 가능한 가설을 추출합니다. | [#1](https://github.com/Pseudo-Lab/no-more-slops/pull/1) · [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [research-readiness-advisor](../tracks/auto-paper/skills/research-readiness-advisor/SKILL.md) | 연구 계획의 준비 상태와 진행 조건을 검토합니다. | [#1](https://github.com/Pseudo-Lab/no-more-slops/pull/1) · [#12](https://github.com/Pseudo-Lab/no-more-slops/pull/12) |
| [topic-selection](../tracks/auto-paper/skills/topic-selection/SKILL.md) | 여러 연구 결과를 겹쳐 본 인사이트로 논문 주제 후보를 내고, 9개 항목 사전 점검표·모의 심사·소액 스모크로 거릅니다. 선행 연구 중복 판정은 prior-work-checker를 씁니다. | [#33](https://github.com/Pseudo-Lab/no-more-slops/pull/33) |
| [research-related-work](../tracks/auto-paper/skills/research-related-work/SKILL.md) | 선행연구의 출처와 BibTeX를 정리합니다. | [#4](https://github.com/Pseudo-Lab/no-more-slops/pull/4) |
| [reuse-recorded-runs](../tracks/auto-paper/skills/reuse-recorded-runs/SKILL.md) | 결과가 나온 뒤 한도·임계값·최종 규칙·반복 횟수를 바꿀 때 기록을 재계산·이어서 실행·부분 재실행으로 재사용하고 짝짓기와 공개를 확인합니다. | [#21](https://github.com/Pseudo-Lab/no-more-slops/pull/21) |
| [sync-paper-results](../tracks/auto-paper/skills/sync-paper-results/SKILL.md) | 실행 기록에서 논문 표·그림 블록을 생성하고, 본문·README에 남은 옛 수치와 PDF 쪽수·참고문헌 시작 쪽을 검사합니다. | [#21](https://github.com/Pseudo-Lab/no-more-slops/pull/21) |
| [translate-paper-to-english](../tracks/auto-paper/skills/translate-paper-to-english/SKILL.md) | 한국어 Word 논문을 구조를 보존한 영문 Word로 번역합니다. | [#4](https://github.com/Pseudo-Lab/no-more-slops/pull/4) |
| [weekly-research-planner](../tracks/auto-paper/skills/weekly-research-planner/SKILL.md) | 연구 주제 MD를 일주일 실험과 4페이지 논문 작성으로 이어지는 일차별 실행 MD 7개로 변환합니다. 벤치마크 기반으로 연구 방향을 설계·선택하는 research-planner와 달리 세션별 순차 실행 파일을 만듭니다. | [#19](https://github.com/Pseudo-Lab/no-more-slops/pull/19) |
| [research-review](../tracks/auto-paper/skills/research-review/SKILL.md) | 현재 폴더의 논문·슬라이드·대본·결과를 찾아 서로 독립된 리뷰어 6명과 과학적 점검 7가지로 발표 전 사전 심사를 하고, P0-P3 수정 순서와 예상 질문을 씁니다. 원고와 결과는 고치지 않습니다. `mock-review-panel`이 원고 하나를 리뷰어 3명에게 보이는 것과 달리 발표 자료와 실험 근거까지 함께 봅니다. | (이 PR) |
| [research-revise](../tracks/auto-paper/skills/research-revise/SKILL.md) | `research-review` 보고서의 지적을 실제 원고·근거와 대조해 검증한 뒤 논문·슬라이드·대본을 함께 고칩니다. 결과를 새로 만들거나 실험을 돌리지 않습니다. | (이 PR) |
| [paper-presentation](../tracks/auto-paper/skills/paper-presentation/SKILL.md) | 현재 저장소의 논문·검증된 결과로 편집 가능한 16:9 학술 발표 PPTX와 시간을 맞춘 슬라이드별 대본을 만듭니다. | (이 PR) |
| [research-companion](../tracks/auto-paper/skills/research-companion/SKILL.md) | 연구 도중 질문·결정·결과·방향 변경을 `research_companion/` 기록과 살아 있는 발표 자료로 남기고, 원래 질문에서 벗어나는지 점검합니다. | (이 PR) |
| [ml-research-integrity](../tracks/auto-paper/skills/ml-research-integrity/SKILL.md) | ML 연구의 설계·실행·평가·보고 전 과정에서 조용한 변경, 완료 위장, 누수, 선택적 보고, 근거 유실을 점검하는 짧은 규칙입니다. | (이 PR) |

## Auto-Application

| 스킬 | 적용 범위 | 최초 정리 PR |
| --- | --- | --- |
| [app-design-review](../tracks/auto-application/skills/app-design-review/SKILL.md) | 네이티브 앱의 디자인 토큰·시각 요소·실제 상호작용을 검토합니다. | [#7](https://github.com/Pseudo-Lab/no-more-slops/pull/7) |
| [app-store-connect-api](../tracks/auto-application/skills/app-store-connect-api/SKILL.md) | App Store Connect 설정·결제 상품·빌드 업로드·TestFlight를 API 키로 처리합니다. 스토어 자료를 만드는 `app-store-release`와 달리 만들어진 자료를 계정에 반영합니다. | [#20](https://github.com/Pseudo-Lab/no-more-slops/pull/20) |
| [app-store-release](../tracks/auto-application/skills/app-store-release/SKILL.md) | iOS 앱의 스토어 메타데이터·스크린샷·심사 제출 묶음을 준비합니다. | [#7](https://github.com/Pseudo-Lab/no-more-slops/pull/7) |
| [constitution-first](../tracks/auto-application/skills/constitution-first/SKILL.md) | 서비스의 개발 원칙과 사람의 의사결정 경계를 먼저 정합니다. | [#10](https://github.com/Pseudo-Lab/no-more-slops/pull/10) |
| [core-feature-with-review](../tracks/auto-application/skills/core-feature-with-review/SKILL.md) | 핵심 기능에 사람이 결과를 확인하는 단계를 포함합니다. | [#10](https://github.com/Pseudo-Lab/no-more-slops/pull/10) |
| [design-conductor](../tracks/auto-application/skills/design-conductor/SKILL.md) | 웹 UI를 만들거나 다듬을 때 impeccable·taste-skill·Emil skills·Playwright MCP를 정해진 순서로 돌리고 충돌을 중재합니다. 네이티브 앱 화면을 검토하는 `app-design-review`와 달리 웹 화면의 제작·검증·수정 반복을 지휘합니다. | [#21](https://github.com/Pseudo-Lab/no-more-slops/pull/21) |
| [env-split](../tracks/auto-application/skills/env-split/SKILL.md) | 개발·운영 환경과 비밀 설정을 분리합니다. | [#10](https://github.com/Pseudo-Lab/no-more-slops/pull/10) |
| [glance-and-guardrails](../tracks/auto-application/skills/glance-and-guardrails/SKILL.md) | 웹 서비스의 정보 위계와 파괴적 동작·사용량 보호 장치를 정리합니다. | [#10](https://github.com/Pseudo-Lab/no-more-slops/pull/10) |
| [global-localization](../tracks/auto-application/skills/global-localization/SKILL.md) | 앱의 언어별 문자열·레이아웃·지역 기본값을 점검합니다. | [#7](https://github.com/Pseudo-Lab/no-more-slops/pull/7) |
| [ios-verify-harness](../tracks/auto-application/skills/ios-verify-harness/SKILL.md) | iOS 시뮬레이터·기기 동작과 무반응 상호작용을 검증합니다. | [#7](https://github.com/Pseudo-Lab/no-more-slops/pull/7) |
| [launch-basics](../tracks/auto-application/skills/launch-basics/SKILL.md) | 웹 서비스의 공개 준비·법적 표기·계정 삭제·퍼널을 점검합니다. | [#10](https://github.com/Pseudo-Lab/no-more-slops/pull/10) |
| [micro-saas-audit](../tracks/auto-application/skills/micro-saas-audit/SKILL.md) | 위 단계의 산출물을 증거에 따라 평가합니다. 현재 스크립트에는 오래오래 전용 경로가 포함됩니다. | [#10](https://github.com/Pseudo-Lab/no-more-slops/pull/10) |
| [micro-saas-week](../tracks/auto-application/skills/micro-saas-week/SKILL.md) | 서비스 제작 단계 스킬을 연결하는 주간 조합 스킬입니다. | [#10](https://github.com/Pseudo-Lab/no-more-slops/pull/10) |
| [model-bakeoff](../tracks/auto-application/skills/model-bakeoff/SKILL.md) | 같은 입력으로 후보 모델을 비교해 품질·비용을 확인합니다. | [#10](https://github.com/Pseudo-Lab/no-more-slops/pull/10) |
| [ship-loop](../tracks/auto-application/skills/ship-loop/SKILL.md) | 단계마다 변경·검증·배포 기록을 반복합니다. | [#10](https://github.com/Pseudo-Lab/no-more-slops/pull/10) |
| [skeleton-on-prod](../tracks/auto-application/skills/skeleton-on-prod/SKILL.md) | 운영 환경에서 동작하는 서비스 골격을 먼저 만듭니다. | [#10](https://github.com/Pseudo-Lab/no-more-slops/pull/10) |
| [decision-log](../tracks/auto-application/skills/decision-log/SKILL.md) | 소유자가 아직 정하지 않은 값·분기·확인 항목을 문서 한 장에 모으고 결정이 나면 닫습니다. | [#34](https://github.com/Pseudo-Lab/no-more-slops/pull/34) |

## Auto-Post

| 스킬 | 적용 범위 | 최초 정리 PR |
| --- | --- | --- |
| [ad-planning](../tracks/auto-post/skills/ad-planning/SKILL.md) | 사람 없이 제품만 나오는 숏폼 광고의 제품 분석·스토리라인·컷별 그림 콘티와 새 컨텍스트 검토 기준을 제공합니다. | [#23](https://github.com/Pseudo-Lab/no-more-slops/pull/23) |
| [design-punctuation](../tracks/auto-post/skills/design-punctuation/SKILL.md) | 제목·캡션 같은 짧은 시각 문구의 불필요한 끝마침표를 정리합니다. 다른 트랙에서도 링크로 재사용합니다. | [#5](https://github.com/Pseudo-Lab/no-more-slops/pull/5) |
| [direct-news-copy](../tracks/auto-post/skills/direct-news-copy/SKILL.md) | 뉴스·카드뉴스·릴스 카피의 반복 해명을 줄이고 사실·계획·검증 범위를 직접 씁니다. 문장부호를 다루는 `design-punctuation`, 제작을 담당하는 `instagram-content`와 구분합니다. | [#18](https://github.com/Pseudo-Lab/no-more-slops/pull/18) |
| [family-reel-meme-preflight](../tracks/auto-post/skills/family-reel-meme-preflight/SKILL.md) | 릴스 편집 전에 국가·플랫폼별 밈 근거와 아기 안전을 선별합니다. | [#9](https://github.com/Pseudo-Lab/no-more-slops/pull/9) |
| [instagram-content](../tracks/auto-post/skills/instagram-content/SKILL.md) | 계정 설정과 출처를 바탕으로 캐러셀·프로필·무음 인포그래픽 릴스를 제작합니다. JSON 장면과 도식에서 시작하며, 촬영 영상 중심의 `instagram-reel` 편집과 구분합니다. | [#5](https://github.com/Pseudo-Lab/no-more-slops/pull/5) |
| [instagram-reel](../tracks/auto-post/skills/instagram-reel/SKILL.md) | 가족 촬영 영상을 세로 릴스로 편집하고 자막·음량·화질을 확인합니다. | [#9](https://github.com/Pseudo-Lab/no-more-slops/pull/9) · [#15](https://github.com/Pseudo-Lab/no-more-slops/pull/15) |
| [ig-publish](../tracks/auto-post/skills/ig-publish/SKILL.md) | 완성된 릴스·사진을 인스타그램과 연결 채널에 올리고 게시 후 결과를 확인합니다. 계정·캡션 형식은 입력으로 받습니다. | [#27](https://github.com/Pseudo-Lab/no-more-slops/pull/27) |
| [phantom-images](../tracks/auto-post/skills/phantom-images/SKILL.md) | Phantom Report의 프로젝트 규칙에 맞춘 사건 이미지와 캐러셀을 제작합니다. | [#3](https://github.com/Pseudo-Lab/no-more-slops/pull/3) |
| [phantom-weekly](../tracks/auto-post/skills/phantom-weekly/SKILL.md) | Phantom Report의 주간 수집·사실 확인·집필·이미지 제작을 조합합니다. | [#3](https://github.com/Pseudo-Lab/no-more-slops/pull/3) |
| [product-cgi-render](../tracks/auto-post/skills/product-cgi-render/SKILL.md) | 확정 콘티에서 회전체 용기 제품을 Blender로 렌더하고 마감·효과음·조립·수치 QC까지 합니다. 촬영 소스 없이 제품 프로필 JSON으로 동작합니다. | [#23](https://github.com/Pseudo-Lab/no-more-slops/pull/23) |
