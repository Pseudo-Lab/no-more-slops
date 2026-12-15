# Week 08 · 플라즈모닉 바이오센서 문헌고찰

**[논문 PDF 열기](paper.pdf)** · [사용한 스킬 3종과 출처](../../README.md#원고-제작에-사용한-스킬) · [파일 명세](manifest.json)

- 임경태 (Gyeongtae Im) · [@darkwingduck-code](https://github.com/darkwingduck-code)
- Auto-Paper · `plasmonic-biosensing-review`
- 활동 주간은 2026년 12월 7–13일이다. 12월 15일에 정리한 저자 교정본 13판을 공유한다.
- 동료 검토를 위해 공개하는 저자 원고이며 출판사 조판 전 단계다. 이번 공유 범위는 본문 PDF와 제작 스킬이다. 논문에서 인용하는 보충자료 S1–S4는 포함하지 않았다.

## 먼저 읽을 곳

| 질문 | 읽을 곳 | 살펴볼 내용 |
| --- | --- | --- |
| 코팅이 두꺼울수록 신호도 커지는가? | 24쪽, §5.3 | 포획량 증가와 금속 표면에서 멀어질 때의 광학적 감도 저하가 서로 다른 방향으로 작용할 수 있다. |
| 검체의 분류와 센서 판독은 어떻게 다른가? | 31쪽, §6.5–6.6 | PCR로 감염을 확인한 사례에서 얻은 혈청 100개 중 SPR 양성은 99개, 판정 보류는 1개였다. |
| 어떤 시료에서 무엇을 측정했는가? | 33–36쪽, 표 4 및 37쪽, 그림 6 | 선정한 응용 연구 21편을 시료와 판독 방식에 따라 비교한다. 그림의 빈도는 이 표본 안에서만 해석한다. |

## 검증과 한계

12판에서 표 4의 단위가 줄 끝에서 분리되던 문제를 고쳤다. 87번 연구의 세척 후 파장 이동은 항체 센서와 대조 센서로 구분했다. 이 수치로 표면에 남은 물질의 질량을 추정하지 않았다. 9.7절에는 21편 중 초록이나 발췌문, 보충자료 등에 의존한 7편의 확인 범위를 밝혔고, 50쪽에는 문헌 검색과 후속 검토에 사용한 도구를 구분했다.

공개용 PDF와 같은 판의 저자 교정본은 첫 쪽의 공개용 표기와 쪽별 관리번호를 제외하고 본문이 일치한다. 표 7개, 참고문헌 133건, 그림 7개와 수식 168개를 대조했다. 교신 이메일, 우편번호와 편집용 강조색은 공개본에서 제외했다. 검증 범위는 문서와 파일의 일치 여부다. 개별 연구의 실험을 재현하거나 제작 스킬의 성능을 비교하지 않았다.

저장소 루트에서 다음 명령으로 구조와 파일 무결성을 확인할 수 있다. 마지막 명령은 공개 PDF의 바이트 수와 SHA-256을 [파일 명세](manifest.json)와 대조한다.

```sh
python -B scripts/check_repository.py
python -B -m unittest discover -s scripts -p 'test_check_repository.py'
python -c "import hashlib,json,pathlib; p=pathlib.Path('tracks/auto-paper/projects/plasmonic-biosensing-review/outputs/week-08'); b=(p/'paper.pdf').read_bytes(); m=json.loads((p/'manifest.json').read_text(encoding='utf-8'))['files'][0]; assert len(b)==m['bytes'] and hashlib.sha256(b).hexdigest()==m['sha256']; print('PDF OK')"
```

## 동료에게 부탁하는 검토

표면에 남은 단백질이 적다는 관찰만으로 표적 검출 성능을 판단하기 어려웠다. 표 4의 시료 준비 조건과 실험 한계가 그 차이를 충분히 설명하는지, 완충액에서 구한 검출한계를 임상 시료의 성능으로 오해할 표현이 남아 있는지 검토해 주세요.

## Acknowledgement

This work was created as part of the No-More-Slops group activities at Pseudo Lab.
