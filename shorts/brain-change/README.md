# (폐기) 뇌의 비밀 3화 · 딱 한 곳이 달라요, 찾을 수 있나요? (59초 · 체험형 그래픽, 새 화면 디자인)

- 본편 59초 + 맨 앞 썸네일 1.5초, 8장면 · 14문장, TTS `ko-KR-Chirp3-HD-Charon` 1.2배속
- 처음 만든 3화 「눈 감고 따라 해 보세요, 점이 사라집니다」(맹점, `shorts/brain-blindspot/`)를 사용자가 **폐기**(마음에 들지 않은 점: 화면 디자인)하고 새 주제 「변화맹」으로 다시 만든 편
- 맹점 편 폴더를 틀로 씀(타이밍 자동 맞춤 `timeline.py`, 문장 기준 `C[i]`), 화면은 새로 디자인
- 대본 · 사실 확인 · 소리 · TTS 검사: `script.md` / 업로드 정보: `youtube-metadata.md` / 콘티: `storyboard.png`
- 완성 영상: `video/brain-change-shorts.mp4`, 썸네일: `thumbnail/thumbnail.png`

## 만드는 방법

```
cd build && python3 gen_footage.py images            # Seedream 일러스트 후보 (이미 footage/cand에 있음)
python3 gen_footage.py edit CAFE_a "Remove the big round wall clock ..."   # 시계 지운 편집본
./build_all.sh --render     # 체험 그림 → 타이밍 → 화면 → 내레이션 → 소리 → 썸네일 → 렌더
python3 gen_storyboard.py   # 렌더 뒤 콘티
```

## 화면 디자인 (맹점 편과 달라진 점)

- 배경: 평평한 남색 격자 → **움직이는 빛 번짐 3개**(보라 · 분홍 · 청록, 영상 내내 천천히 이동) + 필름 입자 + 장면이 바뀔 때 하얀 번쩍임
- 그림: 흰 카드 도형 → **AI 일러스트를 흰 테두리 사진 카드**에 넣고 살짝 기울여 흔들림
- 체험: 깜빡임 + A/B 표시 + **카운트다운 링**, 정답은 노란 원이 튀어나오고 **확대**한 뒤 A/B를 번갈아 보여 줌
- 설명: 글자 카드 대신 **글자가 떨어지는 제목, 막대그래프, 파문 애니메이션, 화면을 실제로 지나가는 문짝, 사람 아이콘 통계, 스포트라이트**
- 제목 글자는 노랑 → 분홍 → 청록 그라데이션 (`grad`)

## 알아 둘 점

- 그라데이션 글자(`background-clip: text`)를 부모에 주고 자식 글자를 GSAP로 움직이면 글자가 안 보임 → 글자마다 `grad`를 줌
- 같은 요소에 `fromTo`를 여러 번 쓰면 첫 tween 전 상태가 마지막 `from` 값이 됨(번쩍임이 처음부터 0.55로 덮여 화면이 뿌옇게 됨) → `set` + `to`로 씀
- SVG 원을 키울 때는 `transformOrigin` 대신 `svgOrigin`
- 도현 · 검은고딕에 없는 글자(·, …, ≠, →, 이모지)는 쓰지 않음

## RunPod 사용액

Seedream 일러스트 10장 + 편집 1장 = 11 × $0.027 ≈ **$0.30**. 잔액은 완성 보고에 적음.
