# 복잡한 생체 시료에서 플라즈모닉 바이오센서의 표면 설계

[논문 PDF · 64쪽](outputs/week-08/paper.pdf) · [Week 08 읽기 안내와 검증 기록](outputs/week-08/README.md)

**Gyeongtae Im (임경태)** · [@darkwingduck-code](https://github.com/darkwingduck-code) · Auto-Paper

혈장에서 단백질이 덜 달라붙는 표면을 만들면 표적도 더 잘 검출할 수 있을까? 이 서술형 문헌고찰은 표면 코팅, 수용체 배치, 시료 전처리가 광학 신호에 미치는 영향을 살핀다. 세척 뒤 남은 물질의 양과 실제 시료에서 표적 유무를 구분하는 능력을 따로 평가한다.

영문 제목은 *Surface Functionalization and Antifouling Engineering of Plasmonic Nanostructures for Optical Biosensing in Complex Biological Media*이다. [Zenodo의 초기 프리프린트](https://doi.org/10.5281/zenodo.23071523) 이후 개정한 저자 원고를 공유한다.

## 원고 제작에 사용한 스킬

| 스킬 | 이번 원고에서 한 일 | 원본과 라이선스 |
| --- | --- | --- |
| [paperbanana](../../skills/paperbanana/SKILL.md) | 방법 설명과 캡션을 바탕으로 Gemini를 이용해 개념도 초안을 제작했다. | [PaperBanana 원본](https://github.com/dwzhu-pku/PaperBanana/blob/836455537e863b5a2f40dace487a782c0bc5ef94/skill/SKILL.md)의 스킬 표기는 [MIT-0](../../skills/paperbanana/LICENSE-MIT-0.txt)이다. [상위 저장소 라이선스](../../skills/paperbanana/LICENSE)도 보존했다. |
| [imagegen](../../skills/imagegen/SKILL.md) | 기존 그림에서 일부 표기와 연결선을 편집했다. | [OpenAI Codex 원본](https://github.com/openai/codex/blob/8cabf5a6cf103cebe338d46346e43e3201e64f41/codex-rs/skills/src/assets/samples/imagegen/SKILL.md) · [Apache-2.0](../../skills/imagegen/LICENSE.txt) |
| [ponytail](../../skills/ponytail/SKILL.md) | Word 원고와 수식 수정 스크립트에서 변경 범위를 좁히고 기존 검증 절차를 재사용했다. | [DietrichGebert/ponytail 원본](https://github.com/DietrichGebert/ponytail/blob/96608e078b2d5ea607c5c3b8b5a54d1c1fba6846/skills/ponytail/SKILL.md) · [MIT](../../skills/ponytail/LICENSE) |

이 저장소에는 세 스킬의 지침과 라이선스를 보관한다. [PaperBanana 실행 안내](../../skills/paperbanana/README.md)와 [Imagegen 참고 자료](../../skills/imagegen/README.md)에 필요한 원본 파일을 연결했다. 그림을 다시 만들려면 [PaperBanana 프로젝트](https://github.com/dwzhu-pku/PaperBanana/tree/836455537e863b5a2f40dace487a782c0bc5ef94)의 환경에서 `skill/run.py`를 실행하거나, [Codex 이미지 도구](https://github.com/openai/codex/tree/8cabf5a6cf103cebe338d46346e43e3201e64f41/codex-rs/skills/src/assets/samples/imagegen)의 실행 환경과 참조 문서를 사용한다. 외부 모델을 호출하면 계정과 비용이 필요할 수 있다. PDF를 읽거나 해시를 확인하는 데는 모델 호출이 필요 없다.

그림 5는 Matplotlib으로 다시 그렸다. 그림 제작 스킬은 논문의 실험값이나 임상적 해석을 검증하는 데 쓰지 않았다. 본문 50쪽에서 구체적인 도구 사용 범위를 확인할 수 있다.

## Acknowledgement

This work was created as part of the No-More-Slops group activities at Pseudo Lab.
